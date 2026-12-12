import asyncio
import importlib

import httpx
import pytest


def module():
    return importlib.import_module("evaluation.ragas_v2.embeddings")


def handler(request):
    import json

    assert request.url.host == "127.0.0.1"
    if request.method == "GET":
        return httpx.Response(
            200,
            json=dict(
                embedding_model="BAAI/bge-m3",
                embedding_revision="cached-sha",
                dimension=1024,
                device="cpu",
                dtype="float32",
            ),
        )
    data = json.loads(request.content)
    assert data["lane"] == "interactive" and len(data["texts"]) <= 4
    return httpx.Response(
        200,
        json=dict(
            model="BAAI/bge-m3",
            revision="cached-sha",
            dimension=1024,
            vectors=[[1.0] + [0.0] * 1023 for _ in data["texts"]],
        ),
    )


def test_existing_sidecar_only_no_models_loaded_and_batch_order():
    m = module()
    emb = m.SidecarEmbeddings(transport=httpx.MockTransport(handler))
    vectors = asyncio.run(emb.aembed_texts(["Xin chào", "hello", "khong dau", "a", "b"]))
    assert len(vectors) == 5 and all(len(v) == 1024 for v in vectors)
    assert emb.fingerprint()["revision"] == "cached-sha"
    with pytest.raises(ValueError):
        m.SidecarEmbeddings(base_url="https://external.example")


@pytest.mark.parametrize("bad", ["zero", "nan", "dimension", "model"])
def test_invalid_real_response_is_rejected(bad):
    m = module()

    def broken(request):
        response = handler(request)
        if request.method == "GET":
            return response
        data = response.json()
        if bad == "zero":
            data["vectors"] = [[0.0] * 1024]
        if bad == "nan":
            data["vectors"] = [["NaN"] + [0.0] * 1023]
        if bad == "dimension":
            data["vectors"] = [[1.0, 0.0]]
        if bad == "model":
            data["model"] = "other-model"
        return httpx.Response(200, json=data)

    with pytest.raises((ValueError, RuntimeError)):
        m.SidecarEmbeddings(transport=httpx.MockTransport(broken)).embed_text("a")


def test_revision_change_is_rejected():
    m = module()
    emb = m.SidecarEmbeddings(
        expected=dict(
            model="BAAI/bge-m3",
            revision="old-sha",
            dimension=1024,
            device="cpu",
            dtype="float32",
            normalized=True,
            base_url="http://127.0.0.1:8001",
        ),
        transport=httpx.MockTransport(handler),
    )
    with pytest.raises(RuntimeError, match="fingerprint"):
        emb.embed_text("a")

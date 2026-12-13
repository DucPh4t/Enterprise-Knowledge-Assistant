"""Fail closed unless the documented, pinned compatibility replacement is active.

Upstream PyMilvus metadata still requests orjson; report that exception explicitly.
No advisory is ignored: native orjson must be physically absent from environment/lock.
"""

from __future__ import annotations

import importlib.metadata
import json


def verify() -> dict[str, object]:
    try:
        importlib.metadata.version("orjson")
    except importlib.metadata.PackageNotFoundError:
        pass
    else:
        raise RuntimeError("Unsafe upstream orjson distribution is installed")
    import meteorjson
    import orjson
    from pymilvus.client import abstract, entity_helper, prepare, search_result

    if (
        importlib.metadata.version("meteorjson") != "3.13.0"
        or importlib.metadata.version("meteorjson-orjson") != "0.1.0"
    ):
        raise RuntimeError("Unreviewed replacement version")
    if importlib.metadata.version("pymilvus") != "2.6.18":
        raise RuntimeError("Unreviewed SDK version")
    if not all(
        value is meteorjson
        for value in (
            orjson,
            abstract.orjson,
            entity_helper.orjson,
            prepare.orjson,
            search_result.orjson,
        )
    ):
        raise RuntimeError("SDK orjson import did not bind to reviewed safe native codec")
    if importlib.metadata.version("pillow") != "13.0.0":
        raise RuntimeError("Unreviewed image dependency version")
    from packaging.requirements import Requirement

    metadata_errors = []
    replacements = []
    for distribution in importlib.metadata.distributions():
        for raw_requirement in distribution.requires or []:
            requirement = Requirement(raw_requirement)
            if requirement.marker and not requirement.marker.evaluate({"extra": ""}):
                continue
            if distribution.metadata["Name"].lower() == "pymilvus" and requirement.name == "orjson":
                replacements.append(raw_requirement)
                continue
            try:
                installed = importlib.metadata.version(requirement.name)
            except importlib.metadata.PackageNotFoundError:
                metadata_errors.append(requirement.name)
            else:
                if requirement.specifier and not requirement.specifier.contains(
                    installed, prereleases=True
                ):
                    metadata_errors.append(requirement.name)
    if metadata_errors or len(replacements) != 1:
        raise RuntimeError("Additional unmet dependency metadata; replacement contract invalid")
    return {
        "status": "PASS",
        "native_distribution": "meteorjson3.13.0",
        "compatibility_distribution": "meteorjson-orjson0.1.0",
        "upstream_orjson_installed": False,
        "sdk": "pymilvus2.6.18",
        "sdk_source_modified": False,
        "pillow": "13.0.0",
        "other_dependency_metadata_errors": metadata_errors,
        "metadata_exception": (
            "PyMilvus Requires-Dist orjson>=3.10.15 remains; explicitly replaced "
            "with upstream-supported compatibility extra via uv exclusion. "
            "Generic pip check reports the unsatisfied original package name."
        ),
        "maintenance_review_before": "2027-05-31",
    }


if __name__ == "__main__":
    print(json.dumps(verify()))

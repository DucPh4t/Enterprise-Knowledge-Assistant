from .data import digest


def recall_key(case, statement):
    return digest(
        [
            case["question"],
            case["reference"],
            case["contexts"],
            case["principal"],
            case["evaluation_as_of"],
            statement,
        ]
    )

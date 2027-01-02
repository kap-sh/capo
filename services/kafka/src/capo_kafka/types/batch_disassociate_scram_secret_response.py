"""Generated from Smithy shape ``com.amazonaws.kafka#BatchDisassociateScramSecretResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_unprocessed_scram_secret
    import capo_kafka.types.__string


class BatchDisassociateScramSecretResponse(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    unprocessed_scram_secrets: NotRequired[
        "capo_kafka.types.__list_of_unprocessed_scram_secret.__listOfUnprocessedScramSecret"
    ]
    """<p>List of errors when disassociating secrets to cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDisassociateScramSecretResponse:
    out: BatchDisassociateScramSecretResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("unprocessedScramSecrets") is not None:
        import capo_kafka.types.__list_of_unprocessed_scram_secret

        out["unprocessed_scram_secrets"] = (
            capo_kafka.types.__list_of_unprocessed_scram_secret._deserialize_json(
                data["unprocessedScramSecrets"]
            )
        )
    return out

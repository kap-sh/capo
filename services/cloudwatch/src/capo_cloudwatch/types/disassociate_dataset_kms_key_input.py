"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DisassociateDatasetKmsKeyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.dataset_identifier


class DisassociateDatasetKmsKeyInput(TypedDict, closed=True):
    dataset_identifier: NotRequired[
        "capo_cloudwatch.types.dataset_identifier.DatasetIdentifier"
    ]
    """<p>Specifies the identifier of the dataset from which to remove the KMS key association. For the <code>default</code> dataset, you can specify either <code>default</code> or the full dataset Amazon Resource Name (ARN) in the format <code>arn:aws:cloudwatch:<i>Region</i>:<i>account-id</i>:dataset/default</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DisassociateDatasetKmsKeyInput) -> dict:
    out: dict = {}
    if "dataset_identifier" in value:
        out["DatasetIdentifier"] = value["dataset_identifier"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: DisassociateDatasetKmsKeyInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dataset_identifier" in value:
        pairs.append(
            (f"{key_prefix}DatasetIdentifier", str(value["dataset_identifier"]))
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateDatasetKmsKeyInput) -> dict:
    out: dict = {}
    if "dataset_identifier" in value:
        out["DatasetIdentifier"] = value["dataset_identifier"]
    return out

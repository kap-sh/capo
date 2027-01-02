"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#DescribeBackupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.backups
    import capo_cloudhsm_v2.types.next_token


class DescribeBackupsResponse(TypedDict, closed=True):
    backups: NotRequired["capo_cloudhsm_v2.types.backups.Backups"]
    """<p>A list of backups.</p>"""
    next_token: NotRequired["capo_cloudhsm_v2.types.next_token.NextToken"]
    """<p>An opaque string that indicates that the response contains only a subset of backups. Use this value in a subsequent <code>DescribeBackups</code> request to get more backups.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeBackupsResponse:
    out: DescribeBackupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Backups") is not None:
        import capo_cloudhsm_v2.types.backups

        out["backups"] = capo_cloudhsm_v2.types.backups._deserialize_aws_json_1_1(
            data["Backups"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeBackupsResponse:
    out: DescribeBackupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Backups") is not None:
        import capo_cloudhsm_v2.types.backups

        out["backups"] = capo_cloudhsm_v2.types.backups._deserialize_cbor(
            data["Backups"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

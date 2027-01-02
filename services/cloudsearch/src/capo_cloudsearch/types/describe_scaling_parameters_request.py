"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DescribeScalingParametersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_name


class DescribeScalingParametersRequest(TypedDict, closed=True):
    domain_name: "capo_cloudsearch.types.domain_name.DomainName"


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeScalingParametersRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DomainName", str(value["domain_name"])))

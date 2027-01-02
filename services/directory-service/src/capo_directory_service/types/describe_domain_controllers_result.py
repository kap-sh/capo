"""Generated from Smithy shape ``com.amazonaws.directoryservice#DescribeDomainControllersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.domain_controllers
    import capo_directory_service.types.next_token


class DescribeDomainControllersResult(TypedDict, closed=True):
    domain_controllers: NotRequired[
        "capo_directory_service.types.domain_controllers.DomainControllers"
    ]
    """<p>List of the <a>DomainController</a> objects that were retrieved.</p>"""
    next_token: NotRequired["capo_directory_service.types.next_token.NextToken"]
    """<p>If not null, more results are available. Pass this value for the <code>NextToken</code> parameter in a subsequent call to <a>DescribeDomainControllers</a> retrieve the next set of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDomainControllersResult:
    out: DescribeDomainControllersResult = {}  # type: ignore[typeddict-item]
    if data.get("DomainControllers") is not None:
        import capo_directory_service.types.domain_controllers

        out["domain_controllers"] = (
            capo_directory_service.types.domain_controllers._deserialize_aws_json_1_1(
                data["DomainControllers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeDomainControllersResult:
    out: DescribeDomainControllersResult = {}  # type: ignore[typeddict-item]
    if data.get("DomainControllers") is not None:
        import capo_directory_service.types.domain_controllers

        out["domain_controllers"] = (
            capo_directory_service.types.domain_controllers._deserialize_cbor(
                data["DomainControllers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

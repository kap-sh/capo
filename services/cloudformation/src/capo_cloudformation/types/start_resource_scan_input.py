"""Generated from Smithy shape ``com.amazonaws.cloudformation#StartResourceScanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.client_request_token
    import capo_cloudformation.types.scan_filters


class StartResourceScanInput(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_cloudformation.types.client_request_token.ClientRequestToken"
    ]
    """<p>A unique identifier for this <code>StartResourceScan</code> request. Specify this token if you plan to retry requests so that CloudFormation knows that you're not attempting to start a new resource scan.</p>"""
    scan_filters: NotRequired["capo_cloudformation.types.scan_filters.ScanFilters"]
    """<p>The scan filters to use.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: StartResourceScanInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_request_token" in value:
        pairs.append(
            (f"{key_prefix}ClientRequestToken", str(value["client_request_token"]))
        )
    if "scan_filters" in value:
        import capo_cloudformation.types.scan_filters

        capo_cloudformation.types.scan_filters._serialize_query(
            value["scan_filters"], pairs, f"{key_prefix}ScanFilters"
        )

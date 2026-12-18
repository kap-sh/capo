"""Generated from Smithy shape ``com.amazonaws.datazone#StartDataSourceRunInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.data_source_id
    import capo_datazone.types.domain_id


class StartDataSourceRunInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain in which to start a data source run.</p>"""
    data_source_identifier: "capo_datazone.types.data_source_id.DataSourceId"
    """<p>The identifier of the data source.</p>"""
    client_token: NotRequired["str"]
    """<p>A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartDataSourceRunInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> StartDataSourceRunInput:
    out: StartDataSourceRunInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("dataSourceIdentifier") is not None:
        out["data_source_identifier"] = data["dataSourceIdentifier"]
    else:
        out["data_source_identifier"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out

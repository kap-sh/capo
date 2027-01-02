"""Generated from Smithy shape ``com.amazonaws.securityhub#OcsfIpFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.ip_filter
    import capo_securityhub.types.ocsf_ip_field


class OcsfIpFilter(TypedDict, closed=True):
    field_name: NotRequired["capo_securityhub.types.ocsf_ip_field.OcsfIpField"]
    """<p>The name of the IP address field to filter on.</p>"""
    filter: NotRequired["capo_securityhub.types.ip_filter.IpFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: OcsfIpFilter) -> dict:
    out: dict = {}
    if "field_name" in value:
        import capo_securityhub.types.ocsf_ip_field

        out["FieldName"] = capo_securityhub.types.ocsf_ip_field._serialize_json(
            value["field_name"]
        )
    if "filter" in value:
        import capo_securityhub.types.ip_filter

        out["Filter"] = capo_securityhub.types.ip_filter._serialize_json(
            value["filter"]
        )
    return out


def _deserialize_json(data: dict) -> OcsfIpFilter:
    out: OcsfIpFilter = {}  # type: ignore[typeddict-item]
    if data.get("FieldName") is not None:
        import capo_securityhub.types.ocsf_ip_field

        out["field_name"] = capo_securityhub.types.ocsf_ip_field._deserialize_json(
            data["FieldName"]
        )
    if data.get("Filter") is not None:
        import capo_securityhub.types.ip_filter

        out["filter"] = capo_securityhub.types.ip_filter._deserialize_json(
            data["Filter"]
        )
    return out

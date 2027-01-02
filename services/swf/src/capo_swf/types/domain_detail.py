"""Generated from Smithy shape ``com.amazonaws.swf#DomainDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_swf.errors import DeserializationError

if TYPE_CHECKING:
    import capo_swf.types.domain_configuration
    import capo_swf.types.domain_info


class DomainDetail(TypedDict, closed=True):
    domain_info: "capo_swf.types.domain_info.DomainInfo"
    """<p>The basic information about a domain, such as its name, status, and description.</p>"""
    configuration: "capo_swf.types.domain_configuration.DomainConfiguration"
    """<p>The domain configuration. Currently, this includes only the domain's retention period.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DomainDetail:
    out: DomainDetail = {}  # type: ignore[typeddict-item]
    if data.get("domainInfo") is not None:
        import capo_swf.types.domain_info

        out["domain_info"] = capo_swf.types.domain_info._deserialize_aws_json_1_0(
            data["domainInfo"]
        )
    else:
        raise DeserializationError("DomainDetail.domain_info required")
    if data.get("configuration") is not None:
        import capo_swf.types.domain_configuration

        out["configuration"] = (
            capo_swf.types.domain_configuration._deserialize_aws_json_1_0(
                data["configuration"]
            )
        )
    else:
        raise DeserializationError("DomainDetail.configuration required")
    return out

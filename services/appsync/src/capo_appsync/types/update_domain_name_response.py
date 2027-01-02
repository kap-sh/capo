"""Generated from Smithy shape ``com.amazonaws.appsync#UpdateDomainNameResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.domain_name_config


class UpdateDomainNameResponse(TypedDict, closed=True):
    domain_name_config: NotRequired[
        "capo_appsync.types.domain_name_config.DomainNameConfig"
    ]
    """<p>The configuration for the <code>DomainName</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDomainNameResponse:
    out: UpdateDomainNameResponse = {}  # type: ignore[typeddict-item]
    if data.get("domainNameConfig") is not None:
        import capo_appsync.types.domain_name_config

        out["domain_name_config"] = (
            capo_appsync.types.domain_name_config._deserialize_json(
                data["domainNameConfig"]
            )
        )
    return out

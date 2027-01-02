"""Generated from Smithy shape ``com.amazonaws.evs#ServiceAccessSecurityGroups``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.security_groups


class ServiceAccessSecurityGroups(TypedDict, closed=True):
    security_groups: NotRequired["capo_evs.types.security_groups.SecurityGroups"]
    """<p>The security groups that allow service access.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ServiceAccessSecurityGroups) -> dict:
    out: dict = {}
    if "security_groups" in value:
        import capo_evs.types.security_groups

        out["securityGroups"] = capo_evs.types.security_groups._serialize_aws_json_1_0(
            value["security_groups"]
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> ServiceAccessSecurityGroups:
    out: ServiceAccessSecurityGroups = {}  # type: ignore[typeddict-item]
    if data.get("securityGroups") is not None:
        import capo_evs.types.security_groups

        out["security_groups"] = (
            capo_evs.types.security_groups._deserialize_aws_json_1_0(
                data["securityGroups"]
            )
        )
    return out

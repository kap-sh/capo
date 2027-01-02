"""Generated from Smithy shape ``com.amazonaws.ssmincidents#Integration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ssm_incidents.errors import DeserializationError, SerializationError
from capo_ssm_incidents.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ssm_incidents.types.pager_duty_configuration


class IntegrationPagerDutyConfigurationMember(TypedDict, closed=True):
    pagerDutyConfiguration: (
        "capo_ssm_incidents.types.pager_duty_configuration.PagerDutyConfiguration"
    )


Integration: TypeAlias = IntegrationPagerDutyConfigurationMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Integration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Integration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "pagerDutyConfiguration" in value:
        import capo_ssm_incidents.types.pager_duty_configuration

        return {
            "pagerDutyConfiguration": capo_ssm_incidents.types.pager_duty_configuration._serialize_json(
                value["pagerDutyConfiguration"]
            )
        }
    else:
        raise SerializationError("Integration: no variant present")


def _deserialize_json(data: dict) -> Integration:
    if data.get("pagerDutyConfiguration") is not None:
        import capo_ssm_incidents.types.pager_duty_configuration

        return {
            "pagerDutyConfiguration": capo_ssm_incidents.types.pager_duty_configuration._deserialize_json(
                data["pagerDutyConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Integration: no recognized variant key")

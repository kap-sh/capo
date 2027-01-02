"""Generated from Smithy shape ``com.amazonaws.rds#OptionSettingsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.option_setting

OptionSettingsList: TypeAlias = list["capo_rds.types.option_setting.OptionSetting"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: OptionSettingsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.option_setting

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.option_setting._serialize_query(
            item, pairs, f"{prefix}.OptionSetting.{n}"
        )


def _serialize_query_flat(
    value: OptionSettingsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.option_setting

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.option_setting._serialize_query(item, pairs, f"{prefix}.{n}")


def _redact_sensitive(value: OptionSettingsList) -> list[Any]:
    import capo_rds.types.option_setting

    return [capo_rds.types.option_setting._redact_sensitive(item) for item in value]

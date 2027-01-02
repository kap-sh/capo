"""Generated from Smithy shape ``com.amazonaws.rds#UserAuthConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.user_auth_config

UserAuthConfigList: TypeAlias = list["capo_rds.types.user_auth_config.UserAuthConfig"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: UserAuthConfigList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.user_auth_config

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.user_auth_config._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: UserAuthConfigList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.user_auth_config

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.user_auth_config._serialize_query(item, pairs, f"{prefix}.{n}")

"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.tag

Tags: TypeAlias = list["capo_elastic_beanstalk.types.tag.Tag"]


# --- awsQuery ser/de ---
def _serialize_query(value: Tags, pairs: list[tuple[str, str]], prefix: str) -> None:
    import capo_elastic_beanstalk.types.tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.tag._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: Tags, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.tag._serialize_query(item, pairs, f"{prefix}.{n}")

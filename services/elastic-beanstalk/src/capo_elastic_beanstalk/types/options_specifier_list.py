"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#OptionsSpecifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.option_specification

OptionsSpecifierList: TypeAlias = list[
    "capo_elastic_beanstalk.types.option_specification.OptionSpecification"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: OptionsSpecifierList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.option_specification

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.option_specification._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: OptionsSpecifierList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.option_specification

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.option_specification._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )

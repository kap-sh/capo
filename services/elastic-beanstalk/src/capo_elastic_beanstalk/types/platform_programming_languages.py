"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#PlatformProgrammingLanguages``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.platform_programming_language

PlatformProgrammingLanguages: TypeAlias = list[
    "capo_elastic_beanstalk.types.platform_programming_language.PlatformProgrammingLanguage"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PlatformProgrammingLanguages:
    import capo_elastic_beanstalk.types.platform_programming_language

    out: PlatformProgrammingLanguages = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.platform_programming_language._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> PlatformProgrammingLanguages:
    import capo_elastic_beanstalk.types.platform_programming_language

    out: PlatformProgrammingLanguages = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.platform_programming_language._deserialize_query(
                child
            )
        )
    return out

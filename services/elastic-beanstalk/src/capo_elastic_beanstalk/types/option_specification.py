"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#OptionSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.configuration_option_name
    import capo_elastic_beanstalk.types.option_namespace
    import capo_elastic_beanstalk.types.resource_name


class OptionSpecification(TypedDict, closed=True):
    resource_name: NotRequired[
        "capo_elastic_beanstalk.types.resource_name.ResourceName"
    ]
    """<p>A unique resource name for a time-based scaling configuration option.</p>"""
    namespace: NotRequired[
        "capo_elastic_beanstalk.types.option_namespace.OptionNamespace"
    ]
    """<p>A unique namespace identifying the option's associated Amazon Web Services resource.</p>"""
    option_name: NotRequired[
        "capo_elastic_beanstalk.types.configuration_option_name.ConfigurationOptionName"
    ]
    """<p>The name of the configuration option.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: OptionSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_name" in value:
        pairs.append((f"{key_prefix}ResourceName", str(value["resource_name"])))
    if "namespace" in value:
        pairs.append((f"{key_prefix}Namespace", str(value["namespace"])))
    if "option_name" in value:
        pairs.append((f"{key_prefix}OptionName", str(value["option_name"])))

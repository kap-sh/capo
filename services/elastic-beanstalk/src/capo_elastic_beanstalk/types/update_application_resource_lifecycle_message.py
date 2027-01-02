"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#UpdateApplicationResourceLifecycleMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name
    import capo_elastic_beanstalk.types.application_resource_lifecycle_config


class UpdateApplicationResourceLifecycleMessage(TypedDict, closed=True):
    application_name: "capo_elastic_beanstalk.types.application_name.ApplicationName"
    """<p>The name of the application.</p>"""
    resource_lifecycle_config: "capo_elastic_beanstalk.types.application_resource_lifecycle_config.ApplicationResourceLifecycleConfig"
    """<p>The lifecycle configuration.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateApplicationResourceLifecycleMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}ApplicationName", str(value["application_name"])))
    import capo_elastic_beanstalk.types.application_resource_lifecycle_config

    capo_elastic_beanstalk.types.application_resource_lifecycle_config._serialize_query(
        value["resource_lifecycle_config"],
        pairs,
        f"{key_prefix}ResourceLifecycleConfig",
    )

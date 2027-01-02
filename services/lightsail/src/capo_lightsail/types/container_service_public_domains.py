"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerServicePublicDomains``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.container_service_public_domains_list
    import capo_lightsail.types.string

ContainerServicePublicDomains: TypeAlias = dict[
    "capo_lightsail.types.string.string",
    "capo_lightsail.types.container_service_public_domains_list.ContainerServicePublicDomainsList",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ContainerServicePublicDomains) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_lightsail.types.container_service_public_domains_list

        out[key] = (
            capo_lightsail.types.container_service_public_domains_list._serialize_aws_json_1_1(
                value
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ContainerServicePublicDomains:
    out: ContainerServicePublicDomains = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_lightsail.types.container_service_public_domains_list

        out[key] = (
            capo_lightsail.types.container_service_public_domains_list._deserialize_aws_json_1_1(
                value
            )
        )
    return out

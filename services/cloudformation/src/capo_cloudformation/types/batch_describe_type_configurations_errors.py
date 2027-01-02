"""Generated from Smithy shape ``com.amazonaws.cloudformation#BatchDescribeTypeConfigurationsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.batch_describe_type_configurations_error

BatchDescribeTypeConfigurationsErrors: TypeAlias = list[
    "capo_cloudformation.types.batch_describe_type_configurations_error.BatchDescribeTypeConfigurationsError"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> BatchDescribeTypeConfigurationsErrors:
    import capo_cloudformation.types.batch_describe_type_configurations_error

    out: BatchDescribeTypeConfigurationsErrors = []
    for child in el.findall("member"):
        out.append(
            capo_cloudformation.types.batch_describe_type_configurations_error._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> BatchDescribeTypeConfigurationsErrors:
    import capo_cloudformation.types.batch_describe_type_configurations_error

    out: BatchDescribeTypeConfigurationsErrors = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudformation.types.batch_describe_type_configurations_error._deserialize_query(
                child
            )
        )
    return out

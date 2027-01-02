"""Generated from Smithy shape ``com.amazonaws.acm#RootHierarchyType``."""

from typing import Literal, TypeAlias, cast

"""<p>The root hierarchy from which a certificate is issued. Valid values:</p> <ul> <li> <p> <code>N2_AMAZON_MANAGED</code> – An Amazon N2 certificate that chains to an Amazon N2 root.</p> </li> <li> <p> <code>N2_SFG2_AMAZON_MANAGED</code> – An Amazon N2 certificate that chains to an Amazon N2 root cross-signed by Starfield G2.</p> </li> </ul>"""
RootHierarchyType: TypeAlias = Literal[
    "N2_AMAZON_MANAGED",
    "N2_SFG2_AMAZON_MANAGED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RootHierarchyType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> RootHierarchyType:
    return cast(RootHierarchyType, data)

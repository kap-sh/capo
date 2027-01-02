"""Generated from Smithy shape ``com.amazonaws.context#AccessControl``."""

from typing import Literal, TypeAlias, cast

"""<p>Indicates who can read a change set's content. You also use these values to filter <code>ListChangeSets</code> and <code>ListCurationProposals</code>. Valid values:</p> <ul> <li> <p> <code>ACL_RESTRICTED</code> - Some callers can't read the content. The restriction comes from one of the following: the access control of one of the change set's operations, the change set's <code>accessControlConfig</code>, or the current access control of a node that one of its operations deletes, mentions without its own access control, or connects to through an edge operation (an endpoint outside the change set, or either endpoint of a deleted edge). A node whose current access control AWS Context can't read also makes the change set <code>ACL_RESTRICTED</code>.</p> </li> <li> <p> <code>NO_ACL</code> - None of these restrictions applies.</p> </li> </ul> <p>A change set that loads an ontology schema is never <code>ACL_RESTRICTED</code>. If you specify any other value as a filter, the request fails with <code>ValidationException</code>.</p>"""
AccessControl: TypeAlias = Literal[
    "ACL_RESTRICTED",
    "NO_ACL",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccessControl) -> str:
    return value


def _deserialize_cbor(data: str) -> AccessControl:
    return cast(AccessControl, data)

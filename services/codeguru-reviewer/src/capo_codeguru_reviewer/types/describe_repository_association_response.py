"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#DescribeRepositoryAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.repository_association
    import capo_codeguru_reviewer.types.tag_map


class DescribeRepositoryAssociationResponse(TypedDict, closed=True):
    repository_association: NotRequired[
        "capo_codeguru_reviewer.types.repository_association.RepositoryAssociation"
    ]
    """<p>Information about the repository association.</p>"""
    tags: NotRequired["capo_codeguru_reviewer.types.tag_map.TagMap"]
    """<p>An array of key-value pairs used to tag an associated repository. A tag is a custom attribute label with two parts:</p> <ul> <li> <p>A <i>tag key</i> (for example, <code>CostCenter</code>, <code>Environment</code>, <code>Project</code>, or <code>Secret</code>). Tag keys are case sensitive.</p> </li> <li> <p>An optional field known as a <i>tag value</i> (for example, <code>111122223333</code>, <code>Production</code>, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case sensitive.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRepositoryAssociationResponse:
    out: DescribeRepositoryAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryAssociation") is not None:
        import capo_codeguru_reviewer.types.repository_association

        out["repository_association"] = (
            capo_codeguru_reviewer.types.repository_association._deserialize_json(
                data["RepositoryAssociation"]
            )
        )
    if data.get("Tags") is not None:
        import capo_codeguru_reviewer.types.tag_map

        out["tags"] = capo_codeguru_reviewer.types.tag_map._deserialize_json(
            data["Tags"]
        )
    return out

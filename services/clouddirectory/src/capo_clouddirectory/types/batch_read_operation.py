"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchReadOperation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.batch_get_link_attributes
    import capo_clouddirectory.types.batch_get_object_attributes
    import capo_clouddirectory.types.batch_get_object_information
    import capo_clouddirectory.types.batch_list_attached_indices
    import capo_clouddirectory.types.batch_list_incoming_typed_links
    import capo_clouddirectory.types.batch_list_index
    import capo_clouddirectory.types.batch_list_object_attributes
    import capo_clouddirectory.types.batch_list_object_children
    import capo_clouddirectory.types.batch_list_object_parent_paths
    import capo_clouddirectory.types.batch_list_object_parents
    import capo_clouddirectory.types.batch_list_object_policies
    import capo_clouddirectory.types.batch_list_outgoing_typed_links
    import capo_clouddirectory.types.batch_list_policy_attachments
    import capo_clouddirectory.types.batch_lookup_policy


class BatchReadOperation(TypedDict, closed=True):
    list_object_attributes: NotRequired[
        "capo_clouddirectory.types.batch_list_object_attributes.BatchListObjectAttributes"
    ]
    """<p>Lists all attributes that are associated with an object.</p>"""
    list_object_children: NotRequired[
        "capo_clouddirectory.types.batch_list_object_children.BatchListObjectChildren"
    ]
    """<p>Returns a paginated list of child objects that are associated with a given object.</p>"""
    list_attached_indices: NotRequired[
        "capo_clouddirectory.types.batch_list_attached_indices.BatchListAttachedIndices"
    ]
    """<p>Lists indices attached to an object.</p>"""
    list_object_parent_paths: NotRequired[
        "capo_clouddirectory.types.batch_list_object_parent_paths.BatchListObjectParentPaths"
    ]
    """<p>Retrieves all available parent paths for any object type such as node, leaf node, policy node, and index node objects. For more information about objects, see <a href="https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directorystructure.html">Directory Structure</a>.</p>"""
    get_object_information: NotRequired[
        "capo_clouddirectory.types.batch_get_object_information.BatchGetObjectInformation"
    ]
    """<p>Retrieves metadata about an object.</p>"""
    get_object_attributes: NotRequired[
        "capo_clouddirectory.types.batch_get_object_attributes.BatchGetObjectAttributes"
    ]
    """<p>Retrieves attributes within a facet that are associated with an object.</p>"""
    list_object_parents: NotRequired[
        "capo_clouddirectory.types.batch_list_object_parents.BatchListObjectParents"
    ]
    """<p>Lists parent objects that are associated with a given object in pagination fashion.</p>"""
    list_object_policies: NotRequired[
        "capo_clouddirectory.types.batch_list_object_policies.BatchListObjectPolicies"
    ]
    """<p>Returns policies attached to an object in pagination fashion.</p>"""
    list_policy_attachments: NotRequired[
        "capo_clouddirectory.types.batch_list_policy_attachments.BatchListPolicyAttachments"
    ]
    """<p>Returns all of the <code>ObjectIdentifiers</code> to which a given policy is attached.</p>"""
    lookup_policy: NotRequired[
        "capo_clouddirectory.types.batch_lookup_policy.BatchLookupPolicy"
    ]
    """<p>Lists all policies from the root of the <a>Directory</a> to the object specified. If there are no policies present, an empty list is returned. If policies are present, and if some objects don't have the policies attached, it returns the <code>ObjectIdentifier</code> for such objects. If policies are present, it returns <code>ObjectIdentifier</code>, <code>policyId</code>, and <code>policyType</code>. Paths that don't lead to the root from the target object are ignored. For more information, see <a href="https://docs.aws.amazon.com/clouddirectory/latest/developerguide/key_concepts_directory.html#key_concepts_policies">Policies</a>.</p>"""
    list_index: NotRequired["capo_clouddirectory.types.batch_list_index.BatchListIndex"]
    """<p>Lists objects attached to the specified index.</p>"""
    list_outgoing_typed_links: NotRequired[
        "capo_clouddirectory.types.batch_list_outgoing_typed_links.BatchListOutgoingTypedLinks"
    ]
    """<p>Returns a paginated list of all the outgoing <a>TypedLinkSpecifier</a> information for an object. It also supports filtering by typed link facet and identity attributes. For more information, see <a href="https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink">Typed Links</a>.</p>"""
    list_incoming_typed_links: NotRequired[
        "capo_clouddirectory.types.batch_list_incoming_typed_links.BatchListIncomingTypedLinks"
    ]
    """<p>Returns a paginated list of all the incoming <a>TypedLinkSpecifier</a> information for an object. It also supports filtering by typed link facet and identity attributes. For more information, see <a href="https://docs.aws.amazon.com/clouddirectory/latest/developerguide/directory_objects_links.html#directory_objects_links_typedlink">Typed Links</a>.</p>"""
    get_link_attributes: NotRequired[
        "capo_clouddirectory.types.batch_get_link_attributes.BatchGetLinkAttributes"
    ]
    """<p>Retrieves attributes that are associated with a typed link.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchReadOperation) -> dict:
    out: dict = {}
    if "list_object_attributes" in value:
        import capo_clouddirectory.types.batch_list_object_attributes

        out["ListObjectAttributes"] = (
            capo_clouddirectory.types.batch_list_object_attributes._serialize_json(
                value["list_object_attributes"]
            )
        )
    if "list_object_children" in value:
        import capo_clouddirectory.types.batch_list_object_children

        out["ListObjectChildren"] = (
            capo_clouddirectory.types.batch_list_object_children._serialize_json(
                value["list_object_children"]
            )
        )
    if "list_attached_indices" in value:
        import capo_clouddirectory.types.batch_list_attached_indices

        out["ListAttachedIndices"] = (
            capo_clouddirectory.types.batch_list_attached_indices._serialize_json(
                value["list_attached_indices"]
            )
        )
    if "list_object_parent_paths" in value:
        import capo_clouddirectory.types.batch_list_object_parent_paths

        out["ListObjectParentPaths"] = (
            capo_clouddirectory.types.batch_list_object_parent_paths._serialize_json(
                value["list_object_parent_paths"]
            )
        )
    if "get_object_information" in value:
        import capo_clouddirectory.types.batch_get_object_information

        out["GetObjectInformation"] = (
            capo_clouddirectory.types.batch_get_object_information._serialize_json(
                value["get_object_information"]
            )
        )
    if "get_object_attributes" in value:
        import capo_clouddirectory.types.batch_get_object_attributes

        out["GetObjectAttributes"] = (
            capo_clouddirectory.types.batch_get_object_attributes._serialize_json(
                value["get_object_attributes"]
            )
        )
    if "list_object_parents" in value:
        import capo_clouddirectory.types.batch_list_object_parents

        out["ListObjectParents"] = (
            capo_clouddirectory.types.batch_list_object_parents._serialize_json(
                value["list_object_parents"]
            )
        )
    if "list_object_policies" in value:
        import capo_clouddirectory.types.batch_list_object_policies

        out["ListObjectPolicies"] = (
            capo_clouddirectory.types.batch_list_object_policies._serialize_json(
                value["list_object_policies"]
            )
        )
    if "list_policy_attachments" in value:
        import capo_clouddirectory.types.batch_list_policy_attachments

        out["ListPolicyAttachments"] = (
            capo_clouddirectory.types.batch_list_policy_attachments._serialize_json(
                value["list_policy_attachments"]
            )
        )
    if "lookup_policy" in value:
        import capo_clouddirectory.types.batch_lookup_policy

        out["LookupPolicy"] = (
            capo_clouddirectory.types.batch_lookup_policy._serialize_json(
                value["lookup_policy"]
            )
        )
    if "list_index" in value:
        import capo_clouddirectory.types.batch_list_index

        out["ListIndex"] = capo_clouddirectory.types.batch_list_index._serialize_json(
            value["list_index"]
        )
    if "list_outgoing_typed_links" in value:
        import capo_clouddirectory.types.batch_list_outgoing_typed_links

        out["ListOutgoingTypedLinks"] = (
            capo_clouddirectory.types.batch_list_outgoing_typed_links._serialize_json(
                value["list_outgoing_typed_links"]
            )
        )
    if "list_incoming_typed_links" in value:
        import capo_clouddirectory.types.batch_list_incoming_typed_links

        out["ListIncomingTypedLinks"] = (
            capo_clouddirectory.types.batch_list_incoming_typed_links._serialize_json(
                value["list_incoming_typed_links"]
            )
        )
    if "get_link_attributes" in value:
        import capo_clouddirectory.types.batch_get_link_attributes

        out["GetLinkAttributes"] = (
            capo_clouddirectory.types.batch_get_link_attributes._serialize_json(
                value["get_link_attributes"]
            )
        )
    return out

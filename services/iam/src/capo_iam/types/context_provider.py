"""Generated from Smithy shape ``com.amazonaws.iam#ContextProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.context_provider_source_key_type
    import capo_iam.types.key_definition_list_type
    import capo_iam.types.subject_type_value_type


class ContextProvider(TypedDict, closed=True):
    key_definition_list: NotRequired[
        "capo_iam.types.key_definition_list_type.keyDefinitionListType"
    ]
    """<p>A list of source-to-target key mappings that define how keys from the external identity provider's assertion or token are mapped into trusted context keys. You can specify from 0 to 10 mappings.</p>"""
    subject_source_key: (
        "capo_iam.types.context_provider_source_key_type.contextProviderSourceKeyType"
    )
    """<p>The source key that is used to derive the subject for the injected trusted context. This value identifies the claim or attribute in the external identity provider's assertion or token that supplies the subject.</p> <p>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: <code>_ . : / = + - @ #</code>. It can't start or end with a space or contain two spaces in a row.</p>"""
    subject_type_value: NotRequired[
        "capo_iam.types.subject_type_value_type.subjectTypeValueType"
    ]
    """<p>A static value for the subject type, such as <code>user</code> or <code>workload</code>.</p> <p>This parameter is optional and is mutually exclusive with <code>SubjectTypeSourceKey</code>. Specify either <code>SubjectTypeValue</code> or <code>SubjectTypeSourceKey</code>, but not both.</p>"""
    subject_type_source_key: NotRequired[
        "capo_iam.types.context_provider_source_key_type.contextProviderSourceKeyType"
    ]
    """<p>The source key that supplies the subject type from the external identity provider's assertion or token.</p> <p>The key can contain only ASCII letters (A-Z, a-z), numbers (0-9), single spaces, and the following characters: <code>_ . : / = + - @ #</code>. It can't start or end with a space or contain two spaces in a row.</p> <p>This parameter is mutually exclusive with <code>SubjectTypeValue</code>. Specify either <code>SubjectTypeSourceKey</code> or <code>SubjectTypeValue</code>, but not both.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ContextProvider, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "key_definition_list" in value:
        import capo_iam.types.key_definition_list_type

        capo_iam.types.key_definition_list_type._serialize_query(
            value["key_definition_list"], pairs, f"{key_prefix}KeyDefinitionList"
        )
    pairs.append((f"{key_prefix}SubjectSourceKey", str(value["subject_source_key"])))
    if "subject_type_value" in value:
        pairs.append(
            (f"{key_prefix}SubjectTypeValue", str(value["subject_type_value"]))
        )
    if "subject_type_source_key" in value:
        pairs.append(
            (f"{key_prefix}SubjectTypeSourceKey", str(value["subject_type_source_key"]))
        )


def _deserialize_query(el: Element) -> ContextProvider:
    out: ContextProvider = {}  # type: ignore[typeddict-item]
    child_key_definition_list = el.find("KeyDefinitionList")
    if child_key_definition_list is not None:
        import capo_iam.types.key_definition_list_type

        out["key_definition_list"] = (
            capo_iam.types.key_definition_list_type._deserialize_query(
                child_key_definition_list
            )
        )
    child_subject_source_key = el.find("SubjectSourceKey")
    if child_subject_source_key is not None:
        out["subject_source_key"] = str(child_subject_source_key.text or "")
    else:
        out["subject_source_key"] = ""
    child_subject_type_value = el.find("SubjectTypeValue")
    if child_subject_type_value is not None:
        out["subject_type_value"] = str(child_subject_type_value.text or "")
    child_subject_type_source_key = el.find("SubjectTypeSourceKey")
    if child_subject_type_source_key is not None:
        out["subject_type_source_key"] = str(child_subject_type_source_key.text or "")
    return out

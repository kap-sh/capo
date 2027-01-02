"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#SNOMEDCTAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehendmedical.types.float
    import capo_comprehendmedical.types.integer
    import capo_comprehendmedical.types.snomedct_attribute_type
    import capo_comprehendmedical.types.snomedct_concept_list
    import capo_comprehendmedical.types.snomedct_entity_category
    import capo_comprehendmedical.types.snomedct_relationship_type
    import capo_comprehendmedical.types.snomedct_trait_list
    import capo_comprehendmedical.types.string


class SNOMEDCTAttribute(TypedDict, closed=True):
    category: NotRequired[
        "capo_comprehendmedical.types.snomedct_entity_category.SNOMEDCTEntityCategory"
    ]
    """<p> The category of the detected attribute. Possible categories include MEDICAL_CONDITION, ANATOMY, and TEST_TREATMENT_PROCEDURE. </p>"""
    type: NotRequired[
        "capo_comprehendmedical.types.snomedct_attribute_type.SNOMEDCTAttributeType"
    ]
    """<p> The type of attribute. Possible types include DX_NAME, ACUITY, DIRECTION, SYSTEM_ORGAN_SITE,TEST_NAME, TEST_VALUE, TEST_UNIT, PROCEDURE_NAME, and TREATMENT_NAME. </p>"""
    score: NotRequired["capo_comprehendmedical.types.float.Float"]
    """<p> The level of confidence that Amazon Comprehend Medical has that the segment of text is correctly recognized as an attribute. </p>"""
    relationship_score: NotRequired["capo_comprehendmedical.types.float.Float"]
    """<p> The level of confidence that Amazon Comprehend Medical has that this attribute is correctly related to this entity. </p>"""
    relationship_type: NotRequired[
        "capo_comprehendmedical.types.snomedct_relationship_type.SNOMEDCTRelationshipType"
    ]
    """<p> The type of relationship that exists between the entity and the related attribute. </p>"""
    id: NotRequired["capo_comprehendmedical.types.integer.Integer"]
    """<p> The numeric identifier for this attribute. This is a monotonically increasing id unique within this response rather than a global unique identifier. </p>"""
    begin_offset: NotRequired["capo_comprehendmedical.types.integer.Integer"]
    """<p> The 0-based character offset in the input text that shows where the attribute begins. The offset returns the UTF-8 code point in the string. </p>"""
    end_offset: NotRequired["capo_comprehendmedical.types.integer.Integer"]
    """<p> The 0-based character offset in the input text that shows where the attribute ends. The offset returns the UTF-8 code point in the string. </p>"""
    text: NotRequired["capo_comprehendmedical.types.string.String"]
    """<p> The segment of input text extracted as this attribute. </p>"""
    traits: NotRequired[
        "capo_comprehendmedical.types.snomedct_trait_list.SNOMEDCTTraitList"
    ]
    """<p> Contextual information for an attribute. Examples include signs, symptoms, diagnosis, and negation. </p>"""
    snomedct_concepts: NotRequired[
        "capo_comprehendmedical.types.snomedct_concept_list.SNOMEDCTConceptList"
    ]
    """<p> The SNOMED-CT concepts specific to an attribute, along with a score indicating the likelihood of the match. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SNOMEDCTAttribute:
    out: SNOMEDCTAttribute = {}  # type: ignore[typeddict-item]
    if data.get("Category") is not None:
        import capo_comprehendmedical.types.snomedct_entity_category

        out["category"] = (
            capo_comprehendmedical.types.snomedct_entity_category._deserialize_aws_json_1_1(
                data["Category"]
            )
        )
    if data.get("Type") is not None:
        import capo_comprehendmedical.types.snomedct_attribute_type

        out["type"] = (
            capo_comprehendmedical.types.snomedct_attribute_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    if data.get("RelationshipScore") is not None:
        out["relationship_score"] = float(data["RelationshipScore"])
    if data.get("RelationshipType") is not None:
        import capo_comprehendmedical.types.snomedct_relationship_type

        out["relationship_type"] = (
            capo_comprehendmedical.types.snomedct_relationship_type._deserialize_aws_json_1_1(
                data["RelationshipType"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("BeginOffset") is not None:
        out["begin_offset"] = data["BeginOffset"]
    if data.get("EndOffset") is not None:
        out["end_offset"] = data["EndOffset"]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("Traits") is not None:
        import capo_comprehendmedical.types.snomedct_trait_list

        out["traits"] = (
            capo_comprehendmedical.types.snomedct_trait_list._deserialize_aws_json_1_1(
                data["Traits"]
            )
        )
    if data.get("SNOMEDCTConcepts") is not None:
        import capo_comprehendmedical.types.snomedct_concept_list

        out["snomedct_concepts"] = (
            capo_comprehendmedical.types.snomedct_concept_list._deserialize_aws_json_1_1(
                data["SNOMEDCTConcepts"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SNOMEDCTAttribute:
    out: SNOMEDCTAttribute = {}  # type: ignore[typeddict-item]
    if data.get("Category") is not None:
        import capo_comprehendmedical.types.snomedct_entity_category

        out["category"] = (
            capo_comprehendmedical.types.snomedct_entity_category._deserialize_cbor(
                data["Category"]
            )
        )
    if data.get("Type") is not None:
        import capo_comprehendmedical.types.snomedct_attribute_type

        out["type"] = (
            capo_comprehendmedical.types.snomedct_attribute_type._deserialize_cbor(
                data["Type"]
            )
        )
    if data.get("Score") is not None:
        out["score"] = float(data["Score"])
    if data.get("RelationshipScore") is not None:
        out["relationship_score"] = float(data["RelationshipScore"])
    if data.get("RelationshipType") is not None:
        import capo_comprehendmedical.types.snomedct_relationship_type

        out["relationship_type"] = (
            capo_comprehendmedical.types.snomedct_relationship_type._deserialize_cbor(
                data["RelationshipType"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("BeginOffset") is not None:
        out["begin_offset"] = data["BeginOffset"]
    if data.get("EndOffset") is not None:
        out["end_offset"] = data["EndOffset"]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("Traits") is not None:
        import capo_comprehendmedical.types.snomedct_trait_list

        out["traits"] = (
            capo_comprehendmedical.types.snomedct_trait_list._deserialize_cbor(
                data["Traits"]
            )
        )
    if data.get("SNOMEDCTConcepts") is not None:
        import capo_comprehendmedical.types.snomedct_concept_list

        out["snomedct_concepts"] = (
            capo_comprehendmedical.types.snomedct_concept_list._deserialize_cbor(
                data["SNOMEDCTConcepts"]
            )
        )
    return out

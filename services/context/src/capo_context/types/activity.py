"""Generated from Smithy shape ``com.amazonaws.context#Activity``."""

from typing import Literal, TypeAlias, cast

"""<p>The activity that generated a change set. Valid values:</p> <ul> <li> <p> <code>DATA_SOURCE_EXTRACTION</code> - AWS Context extracted the content from a connected data source with a model, for example from the documents of an Amazon Bedrock knowledge base.</p> </li> <li> <p> <code>DATA_SOURCE_INGESTION</code> - AWS Context ingested content from a connected data source as a repeatable projection of the source, such as an AWS Glue Data Catalog sync.</p> </li> <li> <p> <code>ENTITY_RESOLUTION</code> - AWS Context merged duplicate entities into one canonical entity.</p> </li> <li> <p> <code>ONTOLOGY_GROUNDING</code> - AWS Context linked an ontology class to the data entities that instantiate it.</p> </li> <li> <p> <code>TRACE_ANALYSIS</code> - AWS Context derived skills and instructions from recorded agent sessions.</p> </li> <li> <p> <code>IMPORT_DATA_DICTIONARY_TASK</code> - An <code>IMPORT_DATA_DICTIONARY</code> task wrote the content. Change sets from earlier <code>IMPORT_VERIFIED_QUERIES</code> tasks can also carry this value.</p> </li> <li> <p> <code>IMPORT_VERIFIED_QUERIES_TASK</code> - An <code>IMPORT_VERIFIED_QUERIES</code> task wrote the content.</p> </li> <li> <p> <code>IMPORT_ONTOLOGY_TASK</code> - An <code>IMPORT_ONTOLOGY</code> task imported an ontology.</p> </li> <li> <p> <code>DIRECT_MODIFICATION</code> - A person, an agent, or an application called <code>CreateChangeSet</code> directly.</p> </li> </ul> <p>If you pass any other value as the <code>ListChangeSets</code> filter, the request fails with <code>ValidationException</code>. A change set can have no activity, so handle an absent <code>generatedBy</code>.</p>"""
Activity: TypeAlias = Literal[
    "DATA_SOURCE_EXTRACTION",
    "DATA_SOURCE_INGESTION",
    "ENTITY_RESOLUTION",
    "ONTOLOGY_GROUNDING",
    "TRACE_ANALYSIS",
    "IMPORT_DATA_DICTIONARY_TASK",
    "IMPORT_VERIFIED_QUERIES_TASK",
    "IMPORT_ONTOLOGY_TASK",
    "DIRECT_MODIFICATION",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Activity) -> str:
    return value


def _deserialize_cbor(data: str) -> Activity:
    return cast(Activity, data)

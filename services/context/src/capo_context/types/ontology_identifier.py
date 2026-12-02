"""Generated from Smithy shape ``com.amazonaws.context#OntologyIdentifier``."""

from typing import TypeAlias

"""<p>Identifies an ontology, by its ID or its full ARN. A full ARN names its owner directly. An AWS managed ontology has an ARN with an empty account segment, for example <code>arn:aws:context:us-east-1::ontology/business-process</code>. An ID without the <code>arn:</code> prefix resolves to your own ontology with that ID, if one exists. Otherwise, a read uses the AWS managed ontology with that ID.</p>"""
OntologyIdentifier: TypeAlias = str

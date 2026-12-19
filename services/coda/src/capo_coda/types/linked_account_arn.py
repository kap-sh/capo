"""Generated from Smithy shape ``com.amazonaws.coda#LinkedAccountArn``."""

from typing import TypeAlias

"""<p>The Amazon Resource Name (ARN) of a linked account. The account segment of the ARN identifies the service provider that the linked account belongs to, and the final segment is the ID of the customer account. Example: <code>arn:aws:coda::111122223333:linked-account/444455556666</code> </p>"""
LinkedAccountArn: TypeAlias = str

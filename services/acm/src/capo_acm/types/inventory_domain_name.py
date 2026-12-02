"""Generated from Smithy shape ``com.amazonaws.acm#InventoryDomainName``."""

from typing import TypeAlias

"""A domain name of 1 to 253 characters, such as example.com, with at most one leading `*.` label. For CONTAINS, it is part of a name, such as example, of at least 3 characters. A shorter CONTAINS value is rejected. EQUALS and IN_DOMAIN accept a 1-character name."""
InventoryDomainName: TypeAlias = str

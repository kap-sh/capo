"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AssociationPublicIdentifier``."""

from typing import TypeAlias

"""<p>The public identifier of a registry record. Identifiers that the registry assigns have the form <code>urn:air:authority:[category/...]name[:kind]</code>, where <code>authority</code> is the publisher's domain, prefixed by the subdomain if one was specified. The value can be any URN of the form <code>urn:air:host:name[?+r-component][?=q-component][#f-component]</code>, where <code>host</code> is a hostname such as the publisher's domain or a subdomain of it, and <code>name</code> is any name that RFC 8141 allows. <code>urn</code> and <code>air</code> aren't case sensitive.</p>"""
AssociationPublicIdentifier: TypeAlias = str

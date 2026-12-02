"""Generated from Smithy shape ``com.amazonaws.context#FileType``."""

from typing import TypeAlias

"""<p>A file type for a connection mapping filter. Valid values:</p> <ul> <li> <p> <code>PDF</code> - PDF documents.</p> </li> <li> <p> <code>DOCX</code> - Microsoft Word documents (.docx).</p> </li> <li> <p> <code>MD</code> - Markdown documents.</p> </li> <li> <p> <code>TXT</code> - Plain text documents.</p> </li> <li> <p> <code>HTML</code> - HTML documents.</p> </li> <li> <p> <code>CSV</code> - Comma-separated values (CSV) files.</p> </li> </ul> <p>If you specify any other value, the request fails with <code>ValidationException</code>.</p>"""
FileType: TypeAlias = str

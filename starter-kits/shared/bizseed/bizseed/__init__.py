"""bizseed: synthetic data for the course's three fictional businesses."""

from .documents import build_documents
from .generate import Options, generate
from .messages import build_messages

__all__ = ["Options", "generate", "build_documents", "build_messages", "build_all"]
__version__ = "1.0.0"


def build_all(opts: Options | None = None):
    """Return (tables, answers, documents) with support messages included as a table."""
    opts = opts or Options()
    tables, answers = generate(opts)
    tables["support_messages"] = build_messages(tables, seed=opts.seed, as_of=opts.as_of)
    return tables, answers, build_documents(opts.businesses)

import re

import pandas as pd
from sklearn.cluster import DBSCAN
from sklearn.feature_extraction.text import TfidfVectorizer

LINE = re.compile(r"^(\S+ \S+) (INFO|WARNING|ERROR) (.+)$")


def parse(text):
    rows = [m.groups() for m in map(LINE.match, text.splitlines()) if m]
    data = pd.DataFrame(rows, columns=["time", "level", "message"])
    data["time"] = pd.to_datetime(data.time, errors="coerce")
    return data.dropna()


def group_errors(data):
    """Milte julte errors ko ML se ek group banata hai."""
    errors = data[data.level == "ERROR"].copy()
    if errors.empty:
        return errors
    # numbers hata do taake "user 5" aur "user 9" same lagein
    cleaned = errors.message.str.replace(r"\d+", "N", regex=True)
    vectors = TfidfVectorizer().fit_transform(cleaned)
    errors["group"] = DBSCAN(eps=0.5, min_samples=1, metric="cosine").fit_predict(vectors)
    return errors


def summary(errors):
    table = errors.groupby("group").agg(example=("message", "first"),
                                        count=("message", "size"),
                                        first_seen=("time", "min"))
    return table.sort_values("count", ascending=False)

from automate_connector.s2132 import s2132_marker


def test_s2132_marker_returns_s2132():
    assert s2132_marker() == "s2132"

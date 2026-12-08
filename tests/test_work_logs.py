import pytest

from supportflow.work_logs import WorkLog


def test_work_log_keeps_minutes_after_negative_addition():
    w1 = WorkLog("W1")
    w1.add_time(25)
    with pytest.raises(ValueError, match="Minutes cannot be negative"):
        w1.add_time(-1)

    assert w1.minutes == 25

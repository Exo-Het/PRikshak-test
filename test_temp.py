from temp import TaskManager, average_rating


def test_average_rating_empty():
    assert average_rating([]) == 0.0


def test_average_rating_values():
    assert average_rating([4, 5, 3]) == 4.0


def test_add_task_tags_not_shared():
    tm = TaskManager()
    t1 = tm.add_task("Task 1")
    t2 = tm.add_task("Task 2")
    t1["tags"].append("urgent")
    assert t2["tags"] == []

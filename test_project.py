import project

# Test that assignments are correctly saved and loaded.


def test_save(tmp_path):
    # Create a temporary file path for the test.
    filename = tmp_path / "test.csv"

    tasks = [
        {"name": "Math homework",
         "subject": "Math",
         "due_date": "2026-11-20",
         "completed": "No"
         }
    ]
    # Save the sample assignments to the temporary CSV file.
    project.save(tasks, filename)
    # Check that the CSV file was created.
    assert filename.exists()
    # Check that the saved assignments match the original data.
    assert project.load(filename) == tasks

# Test that assignments are correctly loaded from a CSV file.


def test_load(tmp_path):
    filename = tmp_path / "test.csv"
    # Write sample assignment data into the CSV file.
    filename.write_text(
        "name,subject,due_date,completed\n"
        "Math homework,Math,2026-11-20,No\n"
    )
    tasks = project.load(filename)
    # Check that the loaded assignments match the expected data.
    assert tasks == [
        {"name": "Math homework",
         "subject": "Math",
         "due_date": "2026-11-20",
         "completed": "No"
         }
    ]

# Test that assignment statistics are calculated correctly.


def test_stats(monkeypatch, capsys):
    tasks = [
        {"name": "Math", "subject": "Math", "due_date": "2026-11-20", "completed": "Yes"},
        {"name": "Physics", "subject": "Physics", "due_date": "2026-11-22", "completed": "No"}
    ]
    # Replace load() with a function that returns the sample assignments.
    monkeypatch.setattr(project, "load", lambda: tasks)
    project.stats()
    captured = capsys.readouterr()
    # Check that the total number of assignments is correct.
    assert "Total tasks: 2" in captured.out
    # Check that the number of completed assignments is correct.
    assert "Completed tasks: 1" in captured.out
    # Check that the number of pending assignments is correct.
    assert "Pending tasks: 1" in captured.out

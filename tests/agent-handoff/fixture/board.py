"""Select visible tasks for the synthetic handoff trial.
The initial implementation intentionally does not meet the project agreement.
"""


def visible_tasks(tasks):
    return sorted(tasks, key=lambda task: task['title'])

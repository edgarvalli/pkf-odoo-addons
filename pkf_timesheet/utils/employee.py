from odoo.api import Environment


def get_subordinates(env: Environment):
    employee = env.user.employee_id
    model = env["hr.employee"]

    if not employee:
        return model

    return env["hr.employee"].search(
        [
            ("id", "child_of", employee.id),
            ("id", "!=", employee.id),
        ]
    )

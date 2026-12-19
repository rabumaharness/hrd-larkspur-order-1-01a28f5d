def packing_report(view):
    rows = list(view.history)
    counts = view.count_by(rows, "status")
    text = 'packing report' + " " + str(view.period) + ": " + str(len(rows)) + " requests handled"
    if counts:
        text += " (" + ", ".join(str(v) + " " + str(k) for k, v in counts.items()) + ")"
    return {"effects": [{"effect": 'file_report', "args": {"body": text}}], "summary": text}

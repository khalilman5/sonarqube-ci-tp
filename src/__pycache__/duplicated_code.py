
def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    return result



def summarize_data(data):
    result = {}
    result["count"] = len(data)
    result["total"] = sum(data)
    result["average"] = result["total"] / max(1, result["count"])
    return result


def summarize_sales(sales):
    return summarize_data(sales)


def summarize_purchases(purchases):
    return summarize_data(purchases)

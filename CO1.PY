lines = [{"line_id":"L1","order_id":"01","qty":2,"unit_centers":150},
          {"line_id":"L2","order_id":"02","qty":1,"unit_centers":400},
         {"line_id":"L1","order_id":"01","qty":3,"unit_centers":150},
         {"line_id":"L3","order_id":"03","qty":5,"unit_centers":100},]

 # expected output:{"01":600,"02":400}

def sum_orders(lines):
    result = {}
    seen = set()

    for line in lines:
        line_id = line["line_id"]

        if line_id in seen:
            continue

        seen.add(line_id)

        order_id = line["order_id"]
        amount = line["qty"] * line["unit_centers"]

        result[order_id] = result.get(order_id, 0) + amount

    return result


print(sum_orders(lines))
import frappe

def validate_qty(doc, method):
    for item in doc.items:
        if not item.sales_order_item:
            continue  # Skip if not linked to SO

        so_qty = frappe.db.get_value(
            "Sales Order Item",
            item.sales_order_item,
            "qty"
        )

        if so_qty and item.qty > so_qty:
            frappe.throw(
                f"Row #{item.idx}: Quantity {item.qty} exceeds Sales Order quantity {so_qty}"
            )

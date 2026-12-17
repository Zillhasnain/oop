 
def adjust_stock(self):
    product_id = self.selected_id(self.tree)

    if product_id is None:
        return

    product = self.db.fetch_all(
        "SELECT name, stock FROM products WHERE id=?",
        (product_id,)
    )[0]

    quantity = simpledialog.askinteger(
        "Stock Adjustment",
        f"Product: {product['name']}\n"
        f"Current Stock: {product['stock']}\n\n"
        "Enter quantity to adjust:",
        minvalue=1,
        parent=self
    )

    if quantity is None:
        return

    add_stock = messagebox.askyesno(
        "Stock Adjustment",
        "Add stock?\n\nYes = Increase Stock\nNo = Decrease Stock"
    )

    if add_stock:
        new_stock = product["stock"] + quantity
    else:
        new_stock = product["stock"] - quantity

    if new_stock < 0:
        messagebox.showerror(
            "Insufficient Stock",
            "Stock cannot be less than zero."
        )
        return

    self.db.execute(
        "UPDATE products SET stock=? WHERE id=?",
        (new_stock, product_id)
    )

    self.app.refresh_all()

    messagebox.showinfo(
        "Success",
        f"Stock updated successfully!\nNew Stock: {new_stock}"
    )


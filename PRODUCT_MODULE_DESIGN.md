# Product Module Design — Roll No. 363

## 1. Module purpose
The Product Module manages the products listed in the online store and their stock information.

## 2. Planned features
- Add a new product.
- View the product list.
- Update product details.
- Delete a product.
- Manage product categories.
- View available stock.
- Increase or decrease stock.
- Keep a record of stock movements.

## 3. Product data fields
| Field | Description |
|---|---|
| Product ID | Unique automatically generated identifier |
| Product Name | Name of the product |
| SKU | Unique product code |
| Category | Product category |
| Price | Selling price |
| Quantity | Available stock quantity |
| Description | Optional product details |

## 4. OOP class plan
- `Product` — represents product information.
- `ProductManager` — handles product operations and validation.
- `Database` — handles database connection and table setup.
- `DashboardApp` — provides the Tkinter user interface.

## 5. Database design proposal
### categories
- `id` — primary key
- `name` — category name

### products
- `id` — primary key
- `name` — product name
- `sku` — unique product code
- `category_id` — reference to categories
- `price` — product price
- `quantity` — available stock
- `description` — product description

### stock_history
- `id` — primary key
- `product_id` — reference to products
- `change_amount` — quantity added or removed
- `reason` — reason for stock movement
- `created_at` — date/time of stock movement

## 6. Validation rules
- Product name and SKU must not be empty.
- SKU should be unique.
- Price and quantity must not be negative.
- Stock should not be reduced below zero.

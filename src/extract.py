import pandas as pd

def extract_and_clean(filepath):
    df = pd.read_csv(filepath)
    df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst = True)
    df['Ship Date']  = pd.to_datetime(df['Ship Date'], dayfirst = True)
    df['Postal Code'] = df['Postal Code'].fillna(0).astype(int).astype(str)
    customers = df[['Customer ID', 'Customer Name', 'Segment']].drop_duplicates()
    orders = df[['Order ID', 'Order Date', 'Ship Date' ,'Ship Mode', 'Customer ID', 'Country', 'City', 'State', 'Postal Code', 'Region']].drop_duplicates()
    products = df[['Product ID', 'Category', 'Sub-Category', 'Product Name']].drop_duplicates()
    sales = df[['Product ID', 'Order ID', 'Sales']].drop_duplicates()
    return {
        'customers': customers,
        'orders': orders,
        'products': products,
        'sales': sales
    }

if __name__ == '__main__':
    tables = extract_and_clean('../train.csv/train.csv')
    for name, df in tables.items():
        print(f"{name}: {len(df)} строк")
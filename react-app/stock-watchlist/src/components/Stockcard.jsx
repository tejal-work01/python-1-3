function StockCard({ symbol, name, price, change }) {
    return (
        <div className="stock-card">
            <h2>{symbol}</h2>
            <h3>{name}</h3>

            <p>Price: ₹{price.toFixed(2)}</p>

            <p className={change >= 0 ? "positive" : "negative"}>
                Change: {change}%
            </p>
        </div>
    );
}

export default StockCard;
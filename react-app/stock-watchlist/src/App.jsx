import Header from "./components/Header";
import StockCard from "./components/Stockcard";
import Footer from "./components/Footer";
import "./App.css";

function App() {

    const stocks = [
        {
            symbol: "INFY",
            name: "Infosys",
            price: 1520.50,
            change: 2.5
        },
        {
            symbol: "TCS",
            name: "Tata Consultancy Services",
            price: 3450.75,
            change: -1.2
        },
        {
            symbol: "WIPRO",
            name: "Wipro",
            price: 520.25,
            change: 1.8
        },
        {
            symbol: "HDFCBANK",
            name: "HDFC Bank",
            price: 1680.00,
            change: -0.8
        },
        {
            symbol: "RELIANCE",
            name: "Reliance Industries",
            price: 2890.50,
            change: 3.4
        }
    ];

    return (
        <div className="app">

            <Header />

            <p className="stock-count">
                {stocks.length} stocks in watchlist
            </p>

            <div className="stock-container">

                {stocks.map((stock) => (
                    <StockCard
                        key={stock.symbol}
                        symbol={stock.symbol}
                        name={stock.name}
                        price={stock.price}
                        change={stock.change}
                    />
                ))}

            </div>

            <Footer />

        </div>
    );
}

export default App;
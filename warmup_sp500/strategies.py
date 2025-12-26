def lump_sum(monthly, start_year, amount, end_year=None):
    """
    Calculate percentage return of a lump sum investment from Jan 1st to Jan 1st.
    
    Args:
        monthly: pandas Series with monthly prices (DatetimeIndex)
        start_year: int, year to start investment (uses January 1st)
        amount: float, initial investment amount
        end_year: int, optional, year to end investment (uses January 1st, default: last available)
    
    Returns:
        float: percentage return (e.g., 150.5 for 150.5% gain)
    """
    import numpy as np
    
    # Start: January 1st of start_year (first month)
    start_price = monthly[monthly.index.year == start_year].iloc[0]
    start_price = float(np.asscalar(start_price) if hasattr(np, 'asscalar') else start_price.item() if hasattr(start_price, 'item') else start_price)
    
    if end_year is None:
        # End: last available value
        end_price = monthly.iloc[-1]
    else:
        # End: January 1st of end_year (first month of that year)
        end_price = monthly[monthly.index.year == end_year].iloc[0]
    
    end_price = float(np.asscalar(end_price) if hasattr(np, 'asscalar') else end_price.item() if hasattr(end_price, 'item') else end_price)
    
    # Calculate and return percentage return
    final_value = amount * (end_price / start_price)
    return float((final_value / amount - 1) * 100)

def dca(monthly, start_year, monthly_contrib, end_year=None):
    """
    Calculate percentage return using Dollar Cost Averaging (DCA) from Jan to Jan.
    
    Args:
        monthly: pandas Series with monthly prices (DatetimeIndex)
        start_year: int, year to start DCA (includes January)
        monthly_contrib: float, monthly contribution amount
        end_year: int, optional, year to end DCA (stops before January of end_year, default: last available)
    
    Returns:
        float: percentage return (e.g., 50.5 for 50.5% gain)
    """
    import numpy as np
    
    if end_year is None:
        # Invest from start_year to the end
        df = monthly[monthly.index.year >= start_year]
        final_price = monthly.iloc[-1]
    else:
        # Invest from start_year up to (but not including) end_year
        # Example: start_year=2000, end_year=2010 → invests Jan 2000 to Dec 2009
        df = monthly[(monthly.index.year >= start_year) & (monthly.index.year < end_year)]
        # Value on January 1st of end_year
        final_price = monthly[monthly.index.year == end_year].iloc[0]
    
    final_price = float(np.asscalar(final_price) if hasattr(np, 'asscalar') else final_price.item() if hasattr(final_price, 'item') else final_price)
    
    shares = 0.0

    # Iterate and ensure we get scalar values
    for date, price in df.items():
        # Force conversion to Python float
        if isinstance(price, (int, float)):
            price_float = float(price)
        else:
            # Handle pandas scalar or Series
            try:
                price_float = float(price)
            except (TypeError, ValueError):
                # If it's a Series with one value, extract it
                price_float = float(price.iloc[0] if hasattr(price, 'iloc') else price)
        shares += monthly_contrib / price_float
    
    # Calculate total invested and final value
    total_invested = float(monthly_contrib * len(df))
    final_value = float(shares * final_price)
    
    # Return percentage return
    return float((final_value / total_invested - 1) * 100)
/**
 * Formats a raw numeric price (in absolute INR Rupees) into a user-friendly Lakhs string.
 * Example: 1250000 -> ₹12.50 Lakh
 */
export const formatPrice = (price) => {
  if (price === undefined || price === null) return "N/A";
  const num = Number(price);
  if (isNaN(num)) return "N/A";
  
  if (num >= 100000) {
    const lakhs = num / 100000;
    return `₹${lakhs.toFixed(2)} Lakh`;
  }
  return `₹${num.toLocaleString("en-IN")}`;
};

/**
 * Formats generic integers or decimals to standard locale groupings.
 */
export const formatNumber = (val) => {
  if (val === undefined || val === null) return "N/A";
  const num = Number(val);
  if (isNaN(num)) return "N/A";
  return num.toLocaleString("en-IN");
};

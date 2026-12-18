async function deleteOrder(orderId, buttonElement) {
  if (!confirm("Are you sure you want to delete this order?")) {
    return;
  }

  const row = buttonElement.closest("tr");

  buttonElement.disabled = true;
  buttonElement.textContent = "...";
  row.style.transition = "opacity 0.3s ease, transform 0.3s ease";
  row.style.opacity = "0.5";

  try {
    const response = await fetch(`/orders/${orderId}/delete`, {
      method: "DELETE",
      headers: {
        "Content-Type": "application/json",
      },
    });

    if (response.ok) {
      row.style.opacity = "0";
      row.style.transform = "translateX(-10px)";
      setTimeout(() => {
        row.remove();
      }, 300);
    } else {
      alert("failed to delete the order");
      row.style.opacity = "1";
      ((buttonElement.disabled = false),
        (buttonElement.textContent = "Delete"));
    }
  } catch (error) {
    console.error("Error:", error);
    alert("An error occurred while deleting the order.");
    row.style.opacity = "1";
    buttonElement.disabled = false;
    buttonElement.textContent = "Delete";
  }
}

async function paymentMethod(orderId, buttonElement) {
  buttonElement.disabled = true;
  buttonElement.innerText = "Processing...";
  try {
    const response = await fetch(`/orders/${orderId}/payment`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
    });
    if (response.ok) {
      const badge = document.createElement("span");
      badge.className = "btn btn-xs btn-success";
      badge.innerText = "Paid";
      buttonElement.replaceWith(badge);
    } else {
      buttonElement.disabled = false;
      buttonElement.innerText = "Unpaid";
      alert("payment failed on server");
    }
  } catch (error) {
    buttonElement.disabled = false;
    buttonElement.innerText = "Unpaid";

    alert("Unable to paid");
  }
}

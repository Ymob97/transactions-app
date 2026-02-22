from flask import Flask, redirect, request, render_template, url_for

app = Flask(__name__)

# Sample data (optionnel)
transactions = [
    {"id": 1, "date": "2023-06-01", "amount": 100},
    {"id": 2, "date": "2023-06-02", "amount": -200},
    {"id": 3, "date": "2023-06-03", "amount": 300},
]


# READ: afficher toutes les transactions
@app.route("/")
def get_transactions():
    balance = sum(t["amount"] for t in transactions)
    return render_template(
        "transactions.html",
        transactions=transactions,
        balance=balance
    )


# CREATE: ajouter une transaction (GET affiche le formulaire, POST traite le formulaire)
@app.route("/add", methods=["GET", "POST"])
def add_transaction():
    if request.method == "POST":
        transaction = {
            "id": len(transactions) + 1,
            "date": request.form["date"],
            "amount": float(request.form["amount"]),
        }
        transactions.append(transaction)
        return redirect(url_for("get_transactions"))

    return render_template("form.html")


# UPDATE: modifier une transaction existante
@app.route("/edit/<int:transaction_id>", methods=["GET", "POST"])
def edit_transaction(transaction_id):
    # retrouver la transaction
    transaction = next(
        (t for t in transactions if t["id"] == transaction_id),
        None
    )

    # si l'id n'existe pas, retour liste
    if transaction is None:
        return redirect(url_for("get_transactions"))

    if request.method == "POST":
        transaction["date"] = request.form["date"]
        transaction["amount"] = float(request.form["amount"])
        return redirect(url_for("get_transactions"))

    return render_template("edit.html", transaction=transaction)


# DELETE: supprimer une transaction
@app.route("/delete/<int:transaction_id>")
def delete_transaction(transaction_id):
    global transactions
    transactions = [t for t in transactions if t["id"] != transaction_id]
    return redirect(url_for("get_transactions"))

@app.route("/search", methods=["GET", "POST"])
def search_transactions():
    if request.method == "POST":
        min_amount = float(request.form["min_amount"])
        max_amount = float(request.form["max_amount"])

        filtered_transactions = [
            t for t in transactions
            if min_amount <= t["amount"] <= max_amount
        ]

        balance = sum(t["amount"] for t in filtered_transactions)

        return render_template(
            "transactions.html",
            transactions=filtered_transactions,
            balance=balance
        )

    return render_template("search.html")

@app.route("/balance")
def total_balance():
    balance = sum(t["amount"] for t in transactions)
    return f"Total Balance: {balance}"
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
meme_dict = {
            "CRINGE": "Qualcosa di eccezionalmente strano o imbarazzante",
            "LOL": "Una risposta comune a qualcosa di divertente",
            "CRAZY": "qualcosa di assurdo",
            "CAMPER": "quuando qualcuno si nasconde per evitare la morte",
            "SHOPPARE": "quando compri qualcosa, viene anche utilizzato per dire. sei uno shoppone. vuol dire che sei uno spendone"
            }
parola = input("Scrivi una parola che non capisci (usa solo lettere maiuscole!): ")

if parola in meme_dict.keys():
    # Cosa fare se la parola è stata trovata?
    print(meme_dict[parola])
else:
    # Cosa fare se la parola non è stata trovata?
    print("la parola cercata non è presente")

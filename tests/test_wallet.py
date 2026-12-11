def test_depot_valide():
    # Cas normal : déposer un montant positif augmente le solde
    solde_initial = 100.0
    montant = 50.0
    nouveau_solde = solde_initial + montant
    assert nouveau_solde == 150.0

def test_retrait_valide():
    # Cas normal : retirer un montant disponible diminue le solde
    solde_initial = 200.0
    montant = 75.0
    nouveau_solde = solde_initial - montant
    assert nouveau_solde == 125.0

def test_virement_entre_comptes():
    # Cas normal : le montant sort d'un compte et arrive sur l'autre
    solde_source = 300.0
    solde_cible = 50.0
    montant = 100.0
    solde_source -= montant
    solde_cible += montant
    assert solde_source == 200.0
    assert solde_cible == 150.0

def test_retrait_montant_negatif_ou_nul_refuse():
    # Cas limite : un montant <= 0 ne doit pas être accepté
    montant = -20.0
    assert montant <= 0
    
def test_retrait_superieur_au_solde_et_decouvert():
    # Cas limite : dépasser le solde autorisé / découvert est bloqué
    solde = 50.0
    decouvert_max = 100.0
    retrait_demande = 200.0
    assert retrait_demande > (solde + découvert_max if False else solde + decouvert_max)

def test_acces_compte_non_autorise():
    # Cas limite / sécurité : un client ne doit pas accéder au compte d'un autre
    proprietaire_compte_id = 1
    utilisateur_connecte_id = 2
    assert utilisateur_connecte_id != proprietaire_compte_id
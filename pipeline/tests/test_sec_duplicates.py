from tremor.sources.sec import form4_issuer_cik, pick_filing

FORM4 = """<?xml version="1.0"?><ownershipDocument>
<issuer><issuerCik>0001724521</issuerCik><issuerName>Arcus Biosciences, Inc.</issuerName><issuerTradingSymbol>RCUS</issuerTradingSymbol></issuer>
<reportingOwner><reportingOwnerId><rptOwnerCik>0000882095</rptOwnerCik><rptOwnerName>GILEAD SCIENCES, INC.</rptOwnerName></reportingOwnerId></reportingOwner>
</ownershipDocument>"""


def test_a_form4_listed_under_two_tracked_companies_belongs_to_the_issuer():
    copies = [{"ticker": "GILD", "_cik": 882095}, {"ticker": "RCUS", "_cik": 1724521}]
    assert form4_issuer_cik(FORM4) == 1724521
    assert pick_filing(copies, form4_issuer_cik(FORM4))["ticker"] == "RCUS"
    assert pick_filing(copies, None)["ticker"] == "GILD"   # unknown issuer: keep the first copy


def test_a_form4_about_another_companys_shares_keeps_no_trades():
    # Sanofi's own copy of a Form 4 about a partner's shares: issuer (the partner) isn't Sanofi
    copies = [{"ticker": "SNY", "_cik": 1121404}]
    f = pick_filing(copies, form4_issuer_cik(FORM4))
    assert f["ticker"] == "SNY" and form4_issuer_cik(FORM4) != f["_cik"]   # sec_job then saves no trades for it

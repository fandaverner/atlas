# Atlasy z antikvariátů

Seřaditelný přehled nabídek z hledání „atlas“ na [muj-antikvariat.cz](https://muj-antikvariat.cz/hledani?q=atlas), i s obrázky.

**Stránka:** https://fandaverner.github.io/atlas/

Řazení podle ceny nebo názvu, hledání v názvu a popisu, filtr ceny od–do a podle antikvariátu, mřížka nebo seznam. Kliknutím na nabídku se otevře přímo u antikvariátu.

## Obnovení dat

Data (`data.json`) jsou stažená 13. 12. 2026. Na obnovení spusť `scrape.py` u sebe na počítači:

```
pip install requests beautifulsoup4
python scrape.py atlas
```

Pak nový `data.json` nahraj do repa. Stahování trvá asi 15–20 minut. Ze serverů GitHubu to nejde, protože muj-antikvariat.cz je odmítá.

Web ukazuje nejvýš 10 000 výsledků jednoho hledání, proto `scrape.py` projde i filtry podle antikvariátů a měst a výsledky sloučí (duplicity odstraní). U slovenských antikvariátů se bere cena v Kč.

# Atlasy z antikvariátů

Seřaditelný přehled nabídek z hledání „atlas“ na [muj-antikvariat.cz](https://muj-antikvariat.cz/hledani?q=atlas), i s obrázky.

**Stránka:** https://fandaverner.github.io/atlas/

Řazení podle ceny nebo názvu, hledání v názvu a popisu, filtr ceny od–do a podle antikvariátu, mřížka nebo seznam. Kliknutím na nabídku se otevře přímo u antikvariátu.

## Obnovení dat

Actions → **Stáhnout data** → *Run workflow*. Stahování trvá asi 15–20 minut, pak se `data.json` sám uloží do repa a stránka se aktualizuje. Do pole lze zadat i jiný hledaný výraz.

Web ukazuje nejvýš 10 000 výsledků jednoho hledání, proto `scrape.py` projde i filtry podle antikvariátů a měst a výsledky sloučí (duplicity odstraní). U slovenských antikvariátů se bere cena v Kč.

Lokálně: `pip install requests beautifulsoup4 && python scrape.py atlas`

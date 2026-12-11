# Inventaire des ressources pour l’or et XAU/USD

Mise à jour du 11 décembre 2026. **57 entrées dans 6 rubriques.** Cet inventaire rassemble les marchés et données à observer, les outils techniques et les méthodes qui répondent à une question concrète sur l’or. Des outils proches figurent ensemble lorsqu’ils servent la même décision. Les horizons indiquent l’usage de la ressource. La disponibilité des données en direct et de l’historique dépend du fournisseur.

| Accès direct | Entrées |
| --- | ---: |
| [Prix de l’or, places et séances](#marches) | 8 |
| [Annonces, consensus et surprises](#macro) | 12 |
| [Taux, devises et marchés liés](#taux) | 11 |
| [Analyse technique des prix](#graphique) | 10 |
| [Volumes, carnet d’ordres et microstructure](#carnet) | 9 |
| [Options or et volatilité implicite](#options) | 7 |

<a id="marches"></a>

## Prix de l’or, places et séances

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| COMEX Gold Futures (GC) | Tick à mois | Suivre le prix coté en dollars par once, identifier le contrat actif, sa taille et son échéance. | [GC](https://www.cmegroup.com/markets/metals/precious/gold.html) · [Spécifications GC](https://www.cmegroup.com/markets/metals/precious/gold.contractSpecs.html) |
| LBMA Gold Price AM et PM | Séance à années | Situer le spot londonien par rapport aux enchères de référence du matin et de l’après-midi. | [LBMA](https://www.lbma.org.uk/prices-and-data/lbma-precious-metal-prices) · [ICE Benchmark Administration](https://www.ice.com/iba/lbma-precious-metals) |
| Dukascopy XAU/USD | Tick à séance | Reconstituer la trajectoire bid/ask du spot sur ce flux autour d’une annonce ou d’une ouverture. | [Dukascopy](https://www.dukascopy.com/swiss/english/marketwatch/historical/) |
| Shanghai Gold Exchange (SGE) | Séance à semaine | Comparer le benchmark de Shanghai et les statistiques de sa place au marché londonien. | [Benchmark SGE](https://en.sge.com.cn/data_BenchmarkPrice) · [Rapport SGE](https://en.sge.com.cn/h5_data_DailyReport) |
| Shanghai Futures Exchange, future or AU et horaires officiels | Tick à séance | Suivre le marché à terme chinois en yuans par gramme et situer ses séances de jour et de nuit. | [Contrat AU](https://www.shfe.com.cn/regulation/exchangerules/productrules/202512/t20251231_829960.html) · [Horaires SHFE](https://www.shfe.com.cn/eng/reports/CalendarHolidays/TradingHours/) |
| MCX Gold, Inde | Séance à semaine | Lire la cotation locale du future or et la mettre en regard du dollar et de la roupie. | [MCX](https://www.mcxindia.com/products/bullion/gold) |
| JPX / Osaka Exchange Gold Standard Futures | Séance à semaine | Observer l’or à terme en yens pendant la séance japonaise. | [JPX](https://www.jpx.co.jp/english/derivatives/products/precious-metals/gold-standard-futures/index.html) |
| World Gold Council, volumes mondiaux de négoce | Jour à mois | Comparer le poids des places, des marchés de gré à gré et des instruments selon la période. | [Goldhub](https://www.gold.org/goldhub/data/gold-trading-volumes) |

<a id="macro"></a>

## Annonces, consensus et surprises

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Federal Reserve, calendrier FOMC, communiqués, projections et conférences | Annonce à trimestre | Dater séparément décision, nouvelles projections de taux et commentaires de la présidence. | [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| CME FedWatch, futures Fed Funds | Avant annonce à mois | Reconstituer les taux directeurs anticipés à chaque échéance avant une décision de la Fed. | [CME FedWatch](https://www.cmegroup.com/tools-information/quikstrike/cme-fedwatch-tool-user-guide.html) |
| Atlanta Fed Market Probability Tracker | Jour à trimestre | Situer la distribution des trajectoires de taux implicites dans les options de taux. | [Fed d’Atlanta](https://www.atlantafed.org/research-and-data/data/market-probability-tracker) |
| BLS, Consumer Price Index | Annonce mensuelle | Comparer la première publication de l’inflation globale et sous-jacente au consensus antérieur. | [BLS CPI](https://www.bls.gov/schedule/news_release/cpi.htm) |
| BLS, Employment Situation | Annonce mensuelle | Suivre créations d’emplois, salaire horaire, chômage et révisions susceptibles de déplacer le dollar et les rendements. | [BLS emploi](https://www.bls.gov/schedule/news_release/empsit.htm) |
| BEA, Personal Income and Outlays et PIB | Annonce à trimestre | Accéder à la publication de l’inflation PCE et au calendrier des chiffres de croissance. | [BEA](https://www.bea.gov/news/schedule) |
| Cleveland Fed Inflation Nowcasting | Jour à mois | Disposer d’une estimation de l’inflation avant le CPI ou le PCE, distincte du sondage de marché. | [Fed de Cleveland](https://www.clevelandfed.org/our-research/indicators-and-data/inflation-nowcasting) |
| Reuters Polls, consensus macro | Avant annonce | Retrouver l’estimation des économistes disponible avant le chiffre et mesurer la surprise. | [Reuters Polls](https://www.lseg.com/en/data-catalogue/economics/economic-macro-forecasts/reuters-polls-consensus) |
| San Francisco Fed, U.S. Monetary Policy Event-Study Database | Fenêtre d’annonce | Comparer les changements de taux et d’actifs autour du communiqué et de la conférence. | [Fed de San Francisco](https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/) |
| TreasuryDirect, adjudications des Treasuries | Annonce à séance | Repérer les adjudications qui coïncident avec un mouvement de taux, de dollar ou d’or. | [TreasuryDirect](https://www.treasurydirect.gov/auctions/auction-announcements/) |
| ALFRED, versions historiques des séries | Annonce à mois | Reconstituer les chiffres économiques disponibles à la date d’un scénario. | [ALFRED](https://alfred.stlouisfed.org/) |
| National Bureau of Statistics of China | Annonce à mois | Situer publication industrielle ou conjoncture chinoise dans les mouvements de la séance asiatique. | [NBS Chine](https://www.stats.gov.cn/english/PressRelease/) |

<a id="taux"></a>

## Taux, devises et marchés liés

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Taux réel américain à 10 ans, FRED DFII10 | Jour à mois | Mesurer l’évolution du rendement réel américain, référence du coût d’opportunité de détenir l’or. | [DFII10](https://fred.stlouisfed.org/series/DFII10) |
| Taux américain à 2 ans et futures sur Treasuries | Minute à mois | Comparer la réaction intrajournalière du future de taux avec l’évolution quotidienne du rendement DGS2. | [DGS2](https://fred.stlouisfed.org/series/DGS2) · [Future 2 ans](https://www.cmegroup.com/markets/interest-rates/us-treasury/2-year-us-treasury-note) |
| Inflation anticipée, point mort à 10 ans et taux à terme 5 ans dans 5 ans | Jour à mois | Séparer les variations d’inflation anticipée de celles des rendements nominaux. | [T10YIE](https://fred.stlouisfed.org/series/T10YIE) · [T5YIFR](https://fred.stlouisfed.org/series/T5YIFR) |
| ICE U.S. Dollar Index (DXY) | Minute à semaine | Mesurer le mouvement du dollar face au panier de l’indice en même temps que XAU/USD. | [ICE DXY](https://www.ice.com/products/194/US-Dollar-Index-Futures) |
| Indice large du dollar de la Fed, DTWEXBGS | Jour à mois | Examiner le dollar par rapport à un panier commercial plus large. | [DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS) |
| EUR/USD, USD/CNH et autres paires de comparaison | Séance à mois | Recalculer l’or en euros ou en yuans et repérer quelle partie du mouvement vient de la devise. Pour l’intraday, utiliser des cours FX horodatés. | [BCE](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) · [CME CNH](https://www.cmegroup.com/markets/fx/cross-rates/usd-cnh/specs) |
| SOFR et marchés du financement en dollars | Jour à semaine | Suivre le coût du financement et les tensions de liquidité susceptibles d’affecter le portage. | [Fed de New York](https://www.newyorkfed.org/markets/reference-rates/sofr) · [OFR Repo](https://www.financialresearch.gov/short-term-funding-monitor/datasets/repo/) |
| VIX actions et MOVE obligataire | Séance à semaine | Situer l’or lorsque la volatilité provient surtout des actions ou des taux. | [Cboe VIX](https://www.cboe.com/tradable_products/vix/) · [ICE MOVE](https://developer.ice.com/fixed-income-data-services/catalog/ice-data-indices-move-index) |
| Spread de crédit haut rendement et indice de stress OFR | Jour à mois | Identifier un épisode de stress financier et comparer le comportement de l’or à celui du dollar. | [FRED OAS](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) · [OFR FSI](https://www.financialresearch.gov/financial-stress-index/) |
| Ratio or/argent et actions minières aurifères GDX | Séance à mois | Comparer l’or à un autre métal précieux et aux producteurs cotés, deux expositions différentes. | [CME Silver](https://www.cmegroup.com/markets/metals/precious/silver.html) · [VanEck GDX](https://www.vaneck.com/us/en/investments/gold-miners-etf-gdx/) |
| Pétrole WTI et Brent, séries EIA | Jour à mois | Relier un choc énergétique aux anticipations d’inflation et au comportement du métal. | [EIA](https://www.eia.gov/dnav/pet/pet_pri_spt_s1_d.htm) |

<a id="graphique"></a>

## Analyse technique des prix

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Structure des prix et analyse multi-unités de temps | Minute à semaine | Cartographier sommets, creux, supports et résistances du jour, de la semaine et des séances précédentes. | [Fidelity](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/overview) |
| Moyennes mobiles SMA/EMA et MACD | Minute à semaine | Décrire direction et vitesse de la tendance sur une unité de temps choisie. | [TA-Lib](https://ta-lib.org/functions/) · [Fidelity](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/overview) |
| Momentum, ROC, RSI et oscillateur stochastique | Minute à semaine | Quantifier accélération, essoufflement ou divergence du mouvement de l’or. | [TA-Lib](https://ta-lib.org/functions/) · [Fidelity](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/overview) |
| ADX et indicateurs directionnels +DI/−DI | Séance à semaine | Distinguer une tendance marquée d’un marché latéral. | [TA-Lib](https://ta-lib.org/functions/) |
| True Range, ATR et ATR normalisé | Minute à semaine | Exprimer l’amplitude d’une bougie ou la distance à un niveau en unités de volatilité récente. | [TA-Lib](https://ta-lib.org/functions/) |
| Bandes de Bollinger et canaux de volatilité | Minute à semaine | Situer le prix dans sa dispersion récente et repérer une contraction ou une expansion. | [TA-Lib](https://ta-lib.org/functions/) · [Fidelity](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/overview) |
| Cassures de range, plus hauts et plus bas glissants | Minute à semaine | Repérer la sortie d’une fourchette, une réintégration ou la tenue d’une cassure à la clôture. | [Fidelity](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/overview) · [TA-Lib](https://ta-lib.org/functions/) |
| Range d’ouverture et niveaux de séance | Minute à séance | Marquer l’ouverture, les extrêmes asiatiques, le passage par Londres et l’ouverture américaine. | [Fidelity](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/overview) |
| Bougies OHLC, amplitude du corps et mèches | Minute à séance | Décrire un rejet, la restitution d’un premier mouvement ou une clôture proche de l’extrême. | [TA-Lib](https://ta-lib.org/functions/) |
| VWAP de séance et VWAP ancré | Minute à séance | Prendre le prix moyen pondéré par le volume du future GC depuis l’ouverture ou une annonce précise. | [TradingView VWAP](https://www.tradingview.com/support/solutions/43000669764-anchored-vwap/) |

<a id="carnet"></a>

## Volumes, carnet d’ordres et microstructure

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Carnet COMEX et meilleures limites acheteur/vendeur | Tick à minute | Mesurer spread, taille affichée et variation de la profondeur autour du prix. | [CME DataMine](https://www.cmegroup.com/market-data/files/cme-group-market-depth-faq.pdf) · [Databento MBP](https://databento.com/docs/schemas/mbp-1) |
| Transactions horodatées et sens d’agression disponible | Tick à minute | Reconstruire la séquence de transactions du future GC et comparer achats et ventes agressifs quand le flux les identifie. | [Databento Trades](https://databento.com/docs/schemas/trades) · [CME Market Data](https://www.cmegroup.com/market-data/real-time-and-historical-data.html) |
| Footprint et Numbers Bars | Tick à séance | Visualiser les volumes achetés et vendus à chaque niveau de prix et leur déséquilibre. | [Sierra Chart](https://www.sierrachart.com/index.php?page=doc/NumbersBars.php) · [Footprint](https://www.tradingview.com/support/solutions/43000726164-volume-footprint-charts-a-complete-guide/) |
| Delta de volume cumulé (CVD) | Tick à séance | Suivre la pression acheteuse ou vendeuse sur le future. La classification dépend du flux et de la plateforme. | [TradingView CVD](https://www.tradingview.com/support/solutions/43000725058-cumulative-volume-delta/) · [Sierra Chart](https://www.sierrachart.com/index.php?page=doc/NumbersBars.php) |
| Volume Profile, point de contrôle et zones de valeur | Minute à semaine | Localiser les prix où le future a réellement échangé le plus de volume. | [Volume Profile](https://www.tradingview.com/support/solutions/43000502040-volume-profile-indicators-basic-concepts/) |
| Market Profile / Time Price Opportunity (TPO) | Minute à séance | Comparer le temps passé à chaque prix et distinguer acceptation et rejet d’un niveau. | [Sierra Chart TPO](https://www.sierrachart.com/index.php?page=doc/StudiesReference/TimePriceOpportunityCharts.html) |
| Bookmap, carte de liquidité | Tick à séance | Voir où la profondeur affichée apparaît, se déplace ou disparaît pendant le mouvement. | [Bookmap](https://bookmap.com/knowledgebase/docs/KB-SettingUpAndOperating-HeatmapMainChart) |
| Volume relatif par heure et par séance | Minute à semaine | Comparer l’activité courante de GC à celle du même créneau sur les séances précédentes. | [CME Volume/OI](https://www.cmegroup.com/market-data/volume-open-interest.html) · [Volume Profile](https://www.tradingview.com/support/solutions/43000502040-volume-profile-indicators-basic-concepts/) |
| Mesures de découverte des prix et d’avance entre places | Tick à séance | Examiner quelle place incorpore une nouvelle information en premier, à horodatages comparables. | [NYU Stern](https://pages.stern.nyu.edu/~jhasbrou/Research/HRVAR/HRVARindex.html) · [Étude Londres–New York](https://opus.lib.uts.edu.au/handle/10453/41414) |

<a id="options"></a>

## Options or et volatilité implicite

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Cboe Gold ETF Volatility Index (GVZ) | Jour à mois | Lire la volatilité implicite à 30 jours des options sur GLD et la comparer à l’amplitude réalisée de l’or. | [Cboe GVZ](https://cdn.cboe.com/resources/indices/governance/Volatility_Index_Methodology_Selected_Broad_Based_Index_Equity_and_ETF_Volatility_Indices.pdf) |
| CME Gold CVOL (GCVL), UpVar, DownVar et skew | Séance à mois | Observer la variance implicite du future or et l’asymétrie entre ses deux côtés. | [CME CVOL](https://www.cmegroup.com/market-data/cme-group-benchmark-administration/cme-group-volatility-indexes-faq.html) |
| Options hebdomadaires or et calendrier d’expiration CME | Annonce à semaine | Repérer les échéances courtes qui encadrent une publication ou une ouverture. | [CME Weekly Options](https://www.cmegroup.com/articles/faqs/metals-weekly-options.html) · [Calendrier CME](https://www.cmegroup.com/tools-information/quikstrike/options-calendar-metals.html) |
| Chaîne d’options, volatilités par strike et par échéance | Séance à mois | Comparer sourire de volatilité, pente entre maturités et prix relatifs des protections. | [Options GC](https://www.cmegroup.com/markets/metals/precious/gold/quotes/options) · [QuikStrike](https://www.cmegroup.com/tools-information/quikstrike/pricing-volatility-strategy-tools.html) |
| Straddle à la monnaie et amplitude implicite | Annonce à échéance | Utiliser la prime du call et du put de même strike comme repère du mouvement valorisé sur la durée. | [QuikStrike](https://www.cmegroup.com/tools-information/quikstrike/pricing-volatility-strategy-tools.html) · [Options GC](https://www.cmegroup.com/markets/metals/precious/gold/quotes/options) |
| Grecs des options et positions ouvertes par strike | Séance à échéance | Repérer concentrations de contrats et sensibilités au prix ou à la volatilité. L’exposition nette des dealers est une estimation. | [CME Greeks](https://www.cmegroup.com/market-data/greeks-and-implied-volatility-data.html) · [CME Heatmap](https://www.cmegroup.com/tools-information/quikstrike/open-interest-heatmap.html) |
| Écart entre volatilité implicite et réalisée | Jour à mois | Comparer le risque valorisé et l’amplitude effectivement réalisée sur des horizons alignés. | [CME CVOL](https://www.cmegroup.com/market-data/cme-group-benchmark-administration/cme-group-volatility-indexes-faq.html) · [Duke ECON 883](https://public.econ.duke.edu/~get/browse/courses/883/Spr16/COURSE-MATERIALS/P03_IVestimation.pdf) |

# Inventaire des ressources pour l’or et XAU/USD

Mis à jour le 11 décembre 2026. **117 entrées dans 13 rubriques, 152 liens distincts dans les fiches.** Chaque entrée indique la ressource, l’horizon où elle est utile, ce qu’elle permet d’observer sur l’or et où la trouver. Les outils qui répondent à la même question figurent ensemble.

**Pour une annonce américaine**, partir du [consensus et de la première publication](#macro), puis comparer le [spot et le future GC](#marches), [les taux et le dollar](#taux) et [les transactions et la profondeur](#carnet).

**Pour lire une séance ou une nuit**, combiner [niveaux et amplitude](#graphique), [volatilité implicite et échéances](#options) et [référence de désactivation du produit](#produit). Un volume mesuré sur GC décrit les échanges du contrat COMEX. Un flux spot XAU/USD représente les cotations de son fournisseur. L’horizon d’un indice de volatilité et l’heure de surveillance du produit s’interprètent séparément.

**Pour situer un mouvement de plusieurs semaines**, consulter [la courbe et le positionnement](#courbe), [les flux physiques et financiers](#flux) et [les travaux sur les régimes de l’or](#regimes). Pour reproduire une analyse, les [méthodes quantitatives](#quantitatif), [outils](#outils) et [supports de formation](#formation) donnent accès aux calculs, documentations et jeux de réplication.

Les séries FRED, publications BLS, rapports CFTC et supports MIT ou Duke offrent des points de départ publics. Les historiques détaillés de carnet, certains consensus et les terminaux professionnels ont des conditions d’accès propres aux fournisseurs. Un lien vers un document d’émetteur permet de retrouver les règles de l’instrument à partir de son identifiant.

| Accès direct | Entrées |
| --- | ---: |
| [Prix de l’or, places et séances](#marches) | 9 |
| [Annonces, consensus et surprises](#macro) | 13 |
| [Taux, devises et marchés liés](#taux) | 12 |
| [Analyse technique des prix](#graphique) | 10 |
| [Volumes, carnet d’ordres et microstructure](#carnet) | 9 |
| [Options or et volatilité implicite](#options) | 8 |
| [Courbe des futures, portage et positionnement](#courbe) | 8 |
| [ETF, banques centrales et marché physique](#flux) | 9 |
| [Actualités, régimes et familles de stratégies](#regimes) | 9 |
| [Méthodes quantitatives et mesure du risque](#quantitatif) | 10 |
| [Outils de données, de graphiques et de simulation](#outils) | 7 |
| [Cours de master et de doctorat, articles et réplications](#formation) | 7 |
| [Produit à barrière, exécution et ressources internes Quant-Trade](#produit) | 6 |

<a id="marches"></a>

## Prix de l’or, places et séances

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| COMEX Gold Futures (GC) | Tick à mois | Suivre le prix coté en dollars par once, identifier le contrat actif, sa taille et son échéance. | [GC](https://www.cmegroup.com/markets/metals/precious/gold.html) · [Spécifications GC](https://www.cmegroup.com/markets/metals/precious/gold.contractSpecs.html) |
| LBMA Gold Price AM et PM | Séance à années | Situer le spot londonien par rapport aux enchères de référence du matin et de l’après-midi. | [LBMA](https://www.lbma.org.uk/prices-and-data/lbma-precious-metal-prices) · [ICE Benchmark Administration](https://www.ice.com/iba/lbma-precious-metals) |
| Dukascopy XAU/USD | Tick à séance | Reconstituer la trajectoire bid/ask du spot sur le flux de ce fournisseur, parmi les cotations de gré à gré, autour d’une annonce ou d’une ouverture. | [Dukascopy](https://www.dukascopy.com/swiss/english/marketwatch/historical/) · [Guide du marché londonien](https://www.lbma.org.uk/publications/the-otc-guide/introduction) |
| Shanghai Gold Exchange (SGE) | Séance à semaine | Comparer le benchmark de Shanghai et les statistiques de sa place au marché londonien. | [Benchmark SGE](https://en.sge.com.cn/data_BenchmarkPrice) · [Rapport SGE](https://en.sge.com.cn/h5_data_DailyReport) |
| Shanghai Futures Exchange, future or AU et horaires officiels | Tick à séance | Suivre le marché à terme chinois en yuans par gramme et situer ses séances de jour et de nuit. | [Contrat AU](https://www.shfe.com.cn/regulation/exchangerules/productrules/202512/t20251231_829960.html) · [Horaires SHFE](https://www.shfe.com.cn/eng/reports/CalendarHolidays/TradingHours/) |
| MCX Gold, Inde | Séance à semaine | Lire la cotation locale du future or et la mettre en regard du dollar et de la roupie. | [MCX](https://www.mcxindia.com/products/bullion/gold) |
| JPX / Osaka Exchange Gold Standard Futures | Séance à semaine | Observer l’or à terme en yens pendant la séance japonaise. | [JPX](https://www.jpx.co.jp/english/derivatives/products/precious-metals/gold-standard-futures/index.html) |
| World Gold Council, volumes mondiaux de négoce | Jour à mois | Comparer le poids des places, des marchés de gré à gré et des instruments selon la période. | [Goldhub](https://www.gold.org/goldhub/data/gold-trading-volumes) |
| Règlement quotidien du contrat GC | Séance à mois | Identifier la fenêtre de calcul du règlement officiel et comparer ce point de référence à la dernière transaction de la séance. | [Méthode CME](https://www.cmegroup.com/content/dam/cmegroup/notices/ser/2025/12/ser-9637.pdf) · [Règlements CME](https://www.cmegroup.com/trading/about-settlements.html) |

<a id="macro"></a>

## Annonces, consensus et surprises

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Federal Reserve, calendrier FOMC, communiqués, projections et conférences | Annonce à trimestre | Dater séparément décision, nouvelles projections de taux et commentaires de la présidence. | [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| CME FedWatch, futures Fed Funds | Avant annonce à mois | Reconstituer les taux directeurs anticipés à chaque échéance avant une décision de la Fed. | [CME FedWatch](https://www.cmegroup.com/tools-information/quikstrike/cme-fedwatch-tool-user-guide.html) |
| Atlanta Fed Market Probability Tracker | Jour à trimestre | Situer la distribution des trajectoires de taux implicites dans les options de taux. | [Fed d’Atlanta](https://www.atlantafed.org/research-and-data/data/market-probability-tracker) |
| BLS, Consumer Price Index | Annonce mensuelle | Comparer la première publication de l’inflation globale et sous-jacente au consensus antérieur. | [BLS CPI](https://www.bls.gov/schedule/news_release/cpi.htm) · [Publications CPI archivées](https://www.bls.gov/bls/news-release/cpi.htm) |
| BLS, Employment Situation | Annonce mensuelle | Suivre créations d’emplois, salaire horaire, chômage et révisions susceptibles de déplacer le dollar et les rendements. | [BLS emploi](https://www.bls.gov/schedule/news_release/empsit.htm) |
| BEA, Personal Income and Outlays et PIB | Annonce à trimestre | Accéder à la publication de l’inflation PCE et au calendrier des chiffres de croissance. | [BEA](https://www.bea.gov/news/schedule) |
| Cleveland Fed Inflation Nowcasting | Jour à mois | Disposer d’une estimation de l’inflation avant le CPI ou le PCE, distincte du sondage de marché. | [Fed de Cleveland](https://www.clevelandfed.org/our-research/indicators-and-data/inflation-nowcasting) |
| Reuters Polls, consensus macro | Avant annonce | Retrouver l’estimation des économistes disponible avant le chiffre et mesurer la surprise. | [Reuters Polls](https://www.lseg.com/en/data-catalogue/economics/economic-macro-forecasts/reuters-polls-consensus) |
| San Francisco Fed, U.S. Monetary Policy Event-Study Database | Fenêtre d’annonce | Comparer les changements de taux et d’actifs autour du communiqué et de la conférence. | [Fed de San Francisco](https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/) |
| TreasuryDirect, adjudications des Treasuries | Annonce à séance | Repérer les adjudications qui coïncident avec un mouvement de taux, de dollar ou d’or. | [TreasuryDirect](https://treasurydirect.gov/auctions/auction-announcements/) |
| ALFRED, versions historiques des séries | Annonce à mois | Reconstituer les chiffres économiques disponibles à la date d’un scénario. | [ALFRED](https://alfred.stlouisfed.org/) |
| National Bureau of Statistics of China | Annonce à mois | Situer publication industrielle ou conjoncture chinoise dans les mouvements de la séance asiatique. | [NBS Chine](https://www.stats.gov.cn/english/PressRelease/) |
| Décisions de la BCE et cours de l’euro | Annonce à séance | Repérer les surprises de politique européenne et comparer les réactions simultanées de l’or en euros et en dollars. | [BCE](https://www.ecb.europa.eu/press/govcdec/mopo/html/index.en.html) · [BCE](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) |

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
| Courbe des futures SOFR et swaps de taux au jour le jour (OIS) | Annonce à mois | Mesurer quelle partie de la trajectoire de taux américaine a été réévaluée et la rapprocher de la réaction de l’or. | [SOFR CME](https://www.cmegroup.com/markets/interest-rates/stirs/three-month-sofr/specs) · [Fed de San Francisco](https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/) |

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
| Cassures de range et canaux de Donchian | Minute à semaine | Repérer la sortie d’une fourchette, une réintégration ou la tenue d’une cassure à la clôture. | [Canaux de Donchian](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/price-channels) · [TA-Lib](https://ta-lib.org/functions/) |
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
| Volume relatif par heure et par séance | Minute à semaine | Comparer l’activité courante de GC à celle du même créneau sur les séances précédentes. | [Databento GLBX.MDP3](https://databento.com/docs/datasets/glbx-mdp3) · [Batten et al.](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0174232) |
| Mesures de découverte des prix et d’avance entre places | Tick à séance | Examiner quelle place incorpore une nouvelle information en premier, à horodatages comparables. | [NYU Stern](https://pages.stern.nyu.edu/~jhasbrou/Research/HRVAR/HRVARindex.html) · [Étude Londres–New York](https://opus.lib.uts.edu.au/handle/10453/41414) |

<a id="options"></a>

## Options or et volatilité implicite

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Cboe Gold ETF Volatility Index (GVZ) | Jour à mois | Lire la volatilité implicite à 30 jours des options sur GLD et la comparer à l’amplitude réalisée de l’or. | [Cboe GVZ](https://cdn.cboe.com/resources/indices/governance/Volatility_Index_Methodology_Selected_Broad_Based_Index_Equity_and_ETF_Volatility_Indices.pdf) · [Série GVZCLS](https://fred.stlouisfed.org/series/GVZCLS/) |
| CME Gold CVOL (GCVL), UpVar, DownVar et skew | Séance à mois | Lire la volatilité implicite à 30 jours des options sur futures or et l’asymétrie de la variance haussière et baissière. | [CME CVOL](https://www.cmegroup.com/market-data/cme-group-benchmark-administration/cme-group-volatility-indexes-faq.html) · [Indice Gold CVOL](https://www.cmegroup.com/markets/metals/precious/gold/overview) |
| Options hebdomadaires or et calendrier d’expiration CME | Annonce à semaine | Repérer les échéances courtes qui encadrent une publication ou une ouverture. | [CME Weekly Options](https://www.cmegroup.com/articles/faqs/metals-weekly-options.html) · [Calendrier CME](https://www.cmegroup.com/tools-information/quikstrike/options-calendar-metals.html) |
| Chaîne d’options, volatilités par strike et par échéance | Séance à mois | Comparer sourire de volatilité, pente entre maturités et prix relatifs des protections. | [Options GC](https://www.cmegroup.com/markets/metals/precious/gold/quotes/options) · [QuikStrike](https://www.cmegroup.com/tools-information/quikstrike/pricing-volatility-strategy-tools.html) |
| Straddle à la monnaie et amplitude implicite | Annonce à échéance | Utiliser la prime du call et du put de même strike comme repère du mouvement valorisé sur la durée. | [QuikStrike](https://www.cmegroup.com/tools-information/quikstrike/pricing-volatility-strategy-tools.html) · [Options GC](https://www.cmegroup.com/markets/metals/precious/gold/quotes/options) |
| Grecs des options et positions ouvertes par strike | Séance à échéance | Repérer concentrations de contrats et sensibilités au prix ou à la volatilité. L’exposition nette des dealers est une estimation. | [CME Greeks](https://www.cmegroup.com/market-data/greeks-and-implied-volatility-data.html) · [CME Heatmap](https://www.cmegroup.com/tools-information/quikstrike/open-interest-heatmap.html) |
| Écart entre volatilité implicite et réalisée | Jour à mois | Comparer le risque valorisé et l’amplitude effectivement réalisée sur des horizons alignés. | [CME CVOL](https://www.cmegroup.com/market-data/cme-group-benchmark-administration/cme-group-volatility-indexes-faq.html) · [Duke ECON 883](https://public.econ.duke.edu/~get/browse/courses/883/Spr16/COURSE-MATERIALS/P03_IVestimation.pdf) |
| Risk reversal à 25 delta | Séance à mois | Comparer pour une même échéance la volatilité du call et du put à 25 delta en valeur absolue. La convention de signe retenue ici est call moins put. | [WGC, exemple sur l’or](https://www.gold.org/download/file/20394/WMM_12_January_3ATH_2%20weeks_1_message.pdf#page=25) · [QuikStrike](https://www.cmegroup.com/tools-information/quikstrike/pricing-volatility-strategy-tools.html) |

<a id="courbe"></a>

## Courbe des futures, portage et positionnement

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Courbe GC, écarts entre échéances et roulement | Séance à mois | Comparer échéance proche et lointaine, mesurer contango ou déport, puis identifier le jour où la série change de contrat. | [GC](https://www.cmegroup.com/markets/metals/precious/gold.html) · [Spécifications GC](https://www.cmegroup.com/markets/metals/precious/gold.contractSpecs.html) · [Contrats continus](https://databento.com/docs/examples/symbology/continuous) |
| Base Londres–COMEX et exchange for physical (EFP) | Séance à semaine | Comparer le spot de Londres et le future de New York à heure, devise et unité communes. Le guide explique comment les deux marchés se relient. | [Guide OTC LBMA](https://www.lbma.org.uk/publications/the-otc-guide/futures-markets-and-exchange-traded-products) · [GC](https://www.cmegroup.com/markets/metals/precious/gold.html) |
| Forwards, swaps et prêts d’or de gré à gré | Jour à trimestre | Décomposer le portage entre financement en dollars et emprunt du métal. La LBMA documente les conventions et publie des agrégats d’activité. | [Prêts et forwards LBMA](https://www.lbma.org.uk/publications/the-otc-guide/lending-and-borrowing-metal) · [LBMA Trade Data](https://www.lbma.org.uk/prices-and-data/lbma-daily-trade-reporting-data) |
| Volumes et intérêt ouvert GC par échéance | Séance à semaine | Repérer le déplacement de l’activité vers une autre maturité et comparer une hausse de prix à l’évolution des contrats ouverts. | [CME Volume/OI](https://www.cmegroup.com/market-data/volume-open-interest.html) |
| CFTC Commitments of Traders désagrégé | Semaine à mois | Comparer producteurs, swap dealers et managed money sur l’or COMEX. Les positions du mardi sont habituellement publiées le vendredi. | [CFTC COT](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm) · [CFTC Data Hub](https://publicreportinghub.cftc.gov/Commitments-of-Traders/Disaggregated-Futures-Only/72hh-3qpy) |
| CFTC Bank Participation Report | Mois | Situer les positions agrégées déclarées par les banques américaines et étrangères sur les dérivés or. | [CFTC BPR](https://www.cftc.gov/MarketReports/BankParticipationReports/index.htm) |
| Marges initiales et de maintenance du future or | Séance à semaine | Dater une variation du collatéral exigé par CME et examiner sa coïncidence avec une réduction de positions. | [CME Margins](https://www.cmegroup.com/markets/metals/precious/gold.margins.html) |
| Règles de roulement et de pondération BCOM et S&P GSCI | Séance à année | Identifier les fenêtres où les fonds indiciels peuvent ajuster leur exposition aux futures sur l’or. | [Bloomberg BCOM](https://professional.bloomberg.com/products/indices/quote/BCOM%3AIND/) · [S&P GSCI](https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-gsci.pdf) |

<a id="flux"></a>

## ETF, banques centrales et marché physique

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Flux des ETF adossés à l’or par région | Semaine à mois | Comparer les entrées et sorties de fonds entre Amérique du Nord, Europe et Asie, avec encours et variations en tonnes. | [Goldhub ETF](https://www.gold.org/goldhub/data/global-gold-backed-etf-holdings-and-flows) |
| SPDR Gold Shares (GLD) et iShares Gold Trust (IAU) | Jour à semaine | Lire chez chaque émetteur l’or détenu et les parts en circulation. Suivre leurs variations évite de confondre souscriptions et simple hausse du prix. | [SPDR GLD](https://www.spdrgoldshares.com/usa/gld/) · [iShares IAU](https://www.ishares.com/us/products/239561/ishares-gold-trust-fund) |
| Réserves d’or des banques centrales | Mois à trimestre | Suivre les changements de quantité officielle pays par pays et distinguer le tonnage de sa valorisation. SAFE fournit un exemple de publication nationale en onces. | [Goldhub réserves](https://www.gold.org/goldhub/data/gold-reserves-by-country) · [FMI IRFCL](https://data.imf.org/Datasets/IRFCL) · [SAFE, quantités et valeurs](https://www.safe.gov.cn/safe/file/file/20261207/71f73273dba2417b9a5006302505d1d1.pdf) |
| Primes et décotes du physique en Chine et en Inde | Jour à semaine | Comparer le prix local à la référence internationale et repérer une demande ou une tension régionale. | [Goldhub primes](https://www.gold.org/goldhub/data/gold-premium) |
| COMEX, stocks d’or et avis de livraison | Jour à mois | Consulter séparément les catégories de métal en entrepôt et les avis de livraison du contrat pour suivre la disponibilité et l’activité de livraison. | [CME stocks et livraisons](https://www.cmegroup.com/solutions/clearing/operations-and-deliveries/nymex-delivery-notices.html) |
| Stocks en coffres et compensation à Londres | Mois | Comparer le métal détenu à Londres et le volume net de transferts compensés, deux mesures distinctes du marché physique. | [LBMA Vaults](https://www.lbma.org.uk/prices-and-data/london-vault-data) · [LBMA Clearing](https://www.lbma.org.uk/prices-and-data/clearing-data) |
| Flux transfrontaliers suisses et retraits de Shanghai | Mois | Suivre les volumes et destinations au départ de la Suisse et observer les retraits d’or physique du SGE comme indice de demande de gros. | [SwissImpex](https://www.bazg.admin.ch/en/swiss-foreign-trade-statistics-gold-silver-and-coins) · [Retraits de Shanghai](https://www.gold.org/goldhub/gold-focus/2026/09/china-gold-market-update-official-buying-accelerated-august) |
| Bijouterie, lingots, pièces et demande technologique | Trimestre à année | Identifier les sources de demande par pays et par usage, exprimées en tonnes. | [Gold Demand Trends](https://www.gold.org/goldhub/data/gold-demand-by-country) · [Méthodologie WGC](https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q3-2026/notes-definitions) |
| Production minière, recyclage et couvertures des producteurs | Trimestre à années | Distinguer offre primaire, offre recyclée et couverture nette des producteurs. L’USGS apporte un deuxième point de vue sur la production minière par pays. | [Gold Demand Trends](https://www.gold.org/goldhub/data/gold-demand-by-country) · [USGS](https://www.usgs.gov/data/mineral-commodity-summaries-2026-data-release) |

<a id="regimes"></a>

## Actualités, régimes et familles de stratégies

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Dépêches financières horodatées et annonces officielles | Seconde à séance | Relier un mouvement soudain de l’or à la première diffusion d’une nouvelle et, si elle existe, à la publication primaire. | [LSEG News](https://www.lseg.com/en/data-analytics/financial-news-service/machine-readable-news) · [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| Indice de risque géopolitique et stress financier | Jour à mois | Comparer un choc géopolitique à un choc financier et observer la réaction du dollar et de l’or dans chacun. | [Étude GPR](https://www.federalreserve.gov/econres/ifdp/measuring-geopolitical-risk.htm) · [OFR FSI](https://www.financialresearch.gov/financial-stress-index/) |
| Attribution des variations de l’or avec GRAM et la Fed de Chicago | Mois à années | Décomposer un mouvement passé et comparer les rôles attribués aux taux réels, aux anticipations d’inflation ou à la demande de protection. | [GRAM](https://www.gold.org/goldhub/tools/gold-return-attribution-model) · [Fed de Chicago](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464) |
| Qaurum et travaux de la BCE sur le rôle de l’or dans les réserves | Trimestre à années | Construire des scénarios de croissance, d’offre, de demande et de diversification officielle. | [Qaurum](https://www.gold.org/goldhub/tools/gold-valuation-model) · [BCE](https://www.ecb.europa.eu/press/other-publications/ire/focus/html/ecb.irebox202506_01~f93400a4aa.en.html) |
| Prévisions des analystes de l’or, enquête annuelle LBMA | Année | Consulter la dispersion des prix moyens, hauts et bas anticipés et les arguments associés aux scénarios extrêmes. | [Enquête LBMA](https://www.lbma.org.uk/prices-and-data/lbma-annual-precious-metals-forecast-survey) |
| Suivi de tendance et momentum temporel | Jour à mois | Utiliser la série et la méthode de réplication AQR comme référence pour évaluer la persistance des rendements du métal. | [AQR](https://www.aqr.com/insights/datasets/time-series-momentum-original-paper-data) · [Fidelity](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/overview) |
| Poursuite ou retour du prix après une surprise macroéconomique | Minute à séance | Comparer la direction et la persistance du premier mouvement selon la surprise et les places ouvertes. | [Article publié](https://www.sciencedirect.com/science/article/abs/pii/S1057521921002209) · [Journal OR](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md) |
| Profils horaires et chevauchement des séances | Minute à semaine | Établir le comportement habituel du spread, du volume et de l’amplitude à une heure donnée avant de qualifier un mouvement d’exceptionnel. | [Batten et al.](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0174232) · [Étude Londres–New York](https://opus.lib.uts.edu.au/handle/10453/41414) |
| Valeur relative or/argent et retour vers une relation estimée | Jour à mois | Étudier l’écart entre les deux métaux à devise commune et la stabilité de leur relation avant toute interprétation du ratio. | [CME Silver](https://www.cmegroup.com/markets/metals/precious/silver.html) · [statsmodels](https://www.statsmodels.org/stable/tsa.html) |

<a id="quantitatif"></a>

## Méthodes quantitatives et mesure du risque

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Volatilité réalisée, variation bipuissance, sauts et pré-moyennage | Tick à jour | Estimer la variabilité de GC ou du spot et distinguer les grands sauts du bruit des cotations intrajournalières. | [Duke ECON 883](https://public.econ.duke.edu/~get/browse/courses/883/Spr16/COURSE-MATERIALS/P03_IVestimation.pdf) · [R highfrequency](https://cran.r-project.org/package=highfrequency) · [Journal of Econometrics](https://doi.org/10.1016/j.jeconom.2010.05.001) |
| EWMA, GARCH et HAR-RV | Séance à mois | Comparer une volatilité récente pondérée, une variance conditionnelle et des composantes journalières, hebdomadaires et mensuelles. | [Python arch](https://arch.readthedocs.io/en/latest/univariate/univariate_volatility_modeling.html) · [Corsi, HAR-RV](https://academic.oup.com/jfec/article-abstract/7/2/174/856522) · [Journal OR volatilité](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md#L119) |
| Régression quantile et excursions favorables ou défavorables | Minute à semaine | Estimer la distribution des plus hauts et plus bas atteints par l’or avant un horizon, au-delà du seul cours final. | [scikit-learn quantiles](https://scikit-learn.org/stable/auto_examples/ensemble/plot_gradient_boosting_quantile.html) · [Journal OR volatilité](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md#L119) |
| Valeurs extrêmes, dépassements de seuil et loi de Pareto généralisée | Séance à mois | Estimer l’ampleur des mouvements rares de l’or dans les queues de sa distribution. | [R extRemes](https://cran.r-project.org/package=extRemes) |
| Premier passage, simulation de trajectoires et options à barrière | Minute à échéance | Évaluer la sensibilité du contact avec un niveau à la volatilité, aux sauts et à la fréquence de surveillance. Le choix du modèle et de la mesure de probabilité doit être explicite. | [QuantLib](https://www.quantlib.org/) · [Moteurs barrières](https://quantlib-python-docs.readthedocs.io/en/latest/pricing_engines/options.html) · [Journal OR barrières](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md#L133) |
| Cointégration, VECM et découverte des prix | Tick à mois | Tester la relation de long terme entre spot et future, puis la vitesse d’ajustement de chaque place. | [statsmodels](https://www.statsmodels.org/stable/tsa.html) · [NYU Stern](https://pages.stern.nyu.edu/~jhasbrou/Research/HRVAR/HRVARindex.html) |
| Modèles de régime et corrélations conditionnelles | Jour à mois | Examiner si les sensibilités communes de l’or, du dollar et des taux changent entre périodes calmes et tendues. | [statsmodels](https://www.statsmodels.org/stable/tsa.html) · [R rmgarch](https://cran.r-project.org/package=rmgarch) |
| Études d’événements à horodatage précis | Annonce à séance | Mesurer les réactions de l’or autour d’un communiqué, d’une conférence ou d’une surprise en les comparant à des fenêtres témoins. | [Fed de San Francisco](https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/) · [Article publié](https://www.sciencedirect.com/science/article/abs/pii/S1057521921002209) |
| Validation chronologique, bootstrap par blocs et correction pour essais multiples | Recherche tous horizons | Évaluer une règle sur des périodes ultérieures et mesurer l’incertitude en tenant compte de la dépendance temporelle et du nombre de variantes examinées. | [TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) · [Bootstrap temporel](https://arch.readthedocs.io/en/latest/bootstrap/timeseries-bootstraps.html) · [Bailey et López de Prado](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551) |
| Calibration des probabilités, diagramme de fiabilité et score de Brier | Séance à mois | Comparer les probabilités de toucher une barrière aux fréquences observées à distance et horizon identiques. | [Calibration scikit-learn](https://scikit-learn.org/stable/auto_examples/calibration/plot_calibration_curve.html) · [Journal OR barrières](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md#L133) |

<a id="outils"></a>

## Outils de données, de graphiques et de simulation

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| CME DataMine, Databento GLBX.MDP3 et LSEG Tick History | Tick à année | Rechercher des transactions, des cotations et un carnet historiques. La place, le schéma souscrit et la profondeur déterminent le contenu livré. | [CME Market Data](https://www.cmegroup.com/market-data/real-time-and-historical-data.html) · [Databento GLBX.MDP3](https://databento.com/docs/datasets/glbx-mdp3) · [LSEG Tick History](https://www.lseg.com/en/data-analytics/market-data/data-feeds/tick-history) |
| Bloomberg Terminal et CME QuikStrike | Séance à mois | Consulter données multi-actifs et événements dans un terminal, puis explorer les prix, volumes ou échéances d’options sur l’or dans QuikStrike. | [Bloomberg Terminal](https://professional.bloomberg.com/products/bloomberg-terminal/) · [QuikStrike](https://www.cmegroup.com/tools-information/quikstrike.html) |
| Pine Script et TA-Lib | Minute à mois | Tracer une règle à partir des prix de l’or puis en reproduire les calculs sur les mêmes bougies, avec des paramètres explicites. | [Pine Script](https://www.tradingview.com/pine-script-docs/) · [TA-Lib](https://ta-lib.org/functions/) |
| Sierra Chart et Bookmap | Tick à séance | Examiner un épisode sur GC avec les transactions détaillées ou l’historique de liquidité affichée selon le flux disponible. | [Sierra Chart](https://www.sierrachart.com/index.php?page=doc/NumbersBars.php) · [Bookmap](https://bookmap.com/knowledgebase/docs/KB-SettingUpAndOperating-HeatmapMainChart) |
| Calendriers de marché, fuseaux et séances partielles | Tick à année | Aligner Shanghai, Londres et New York, y compris les décalages de changement d’heure et les fermetures anticipées. | [Horaires CME](https://www.cmegroup.com/trading-hours) · [exchange_calendars](https://github.com/gerrymanoim/exchange_calendars) · [Horaires SHFE](https://www.shfe.com.cn/eng/reports/CalendarHolidays/TradingHours/) |
| DuckDB et fichiers Parquet horodatés | Tick à années | Rapprocher plusieurs historiques volumineux par instrument et par heure, en conservant séparément l’heure de marché et l’heure de réception quand elles existent. | [DuckDB](https://duckdb.org/docs/stable/data/parquet/overview) · [Databento GLBX.MDP3](https://databento.com/docs/datasets/glbx-mdp3) |
| Simulation événementielle avec NautilusTrader | Tick à semaine | Rejouer les transactions et les cotations dans leur ordre, avec échéance réelle, modèle d’exécution, commissions et glissement documentés. | [NautilusTrader](https://nautilustrader.io/docs/latest/concepts/backtesting/) · [Contrats continus](https://databento.com/docs/examples/symbology/continuous) |

<a id="formation"></a>

## Cours de master et de doctorat, articles et réplications

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| MIT Sloan 15.401, supports sur les forwards et futures | Formation, terme et portage | Les diapositives du cours donnent les bases pour relier spot, coûts de portage et prix des contrats sur l’or. | [MIT Sloan](https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/resources/mit15_401f08_lec08/) |
| Dauphine-PSL, master 203 Financial Markets | Formation, produits et risques | Repérer dans le programme les enseignements sur matières premières, dérivés et gestion des risques, applicables au future GC et à ses options. | [Dauphine PSL](https://dauphine.psl.eu/formations/masters/finance/m2-financial-markets/programme) |
| Duke ECON 883, économétrie des données à haute fréquence | Formation, tick à jour | Accéder aux notes de cours sur la variance intégrée et les observations intrajournalières pour construire une mesure de volatilité de l’or. | [Duke](https://public.econ.duke.edu/~get/browse/courses/883/Spr16/883spr16.html) · [Duke ECON 883](https://public.econ.duke.edu/~get/browse/courses/883/Spr16/COURSE-MATERIALS/P03_IVestimation.pdf) |
| Oxford Mathematical and Computational Finance et Princeton ORFE | Formation, options et simulation | Repérer les modules de calcul stochastique, méthodes numériques et simulation utiles pour modéliser les trajectoires et les barrières. | [Oxford](https://www.maths.ox.ac.uk/study-here/postgraduate-study/msc-mathematical-and-computational-finance) · [Princeton ORFE](https://orfe.princeton.edu/graduate/courses) |
| Mini-cours doctoral de microstructure de Kyle et manuel de praticien de Larry Harris | Formation, carnet et exécution | Relier teneurs de marché, taille du tick, contenu informationnel des ordres et coût de transaction aux observations sur GC. | [Stockholm School of Economics](https://www.hhs.se/contentassets/90541cf41dfb482eaaec8815bb2f2601/kyle-phd-microstructure-syllabus-stockholm-2019-02.pdf#page=1) · [Oxford University Press](https://academic.oup.com/book/52292) |
| NYU Stern, page de réplication de Joel Hasbrouck | Recherche, tick à séance | Accéder aux programmes, sorties et documents de « Price Discovery in High Resolution » pour reproduire une méthode d’attribution de la découverte des prix. | [NYU Stern](https://pages.stern.nyu.edu/~jhasbrou/Research/HRVAR/HRVARindex.html) |
| Articles empiriques sur l’or à Londres, New York et Shanghai | Recherche, minute à séance | Comparer trois protocoles publiés sur le rôle du spot, des futures et des surprises macroéconomiques selon la place et la séance. | [Étude Londres–New York](https://opus.lib.uts.edu.au/handle/10453/41414) · [Article publié](https://www.sciencedirect.com/science/article/abs/pii/S1057521921002209) · [Journal of Futures Markets](https://doi.org/10.1002/fut.21938) |

<a id="produit"></a>

## Produit à barrière, exécution et ressources internes Quant-Trade

| Ressource | Horizon utile | Apport pour l’or | Où la trouver |
| --- | --- | --- | --- |
| Conditions définitives et document d’informations clés du turbo | Avant sélection à échéance | Retrouver les documents par identifiant de l’instrument auprès de l’émetteur. Y lire référence de l’or, devise, parité, barrière et horaires d’observation. | [Documents émetteur HSBC](https://www.hsbc-zertifikate.de/home/werbehinweise) · [HSBC](https://www.hsbc-zertifikate.de/home/faq/Knock-out-Produkte.html) · [AMF](https://www.amf-france.org/fr/espace-epargnants/comprendre-les-produits-financiers/produits-complexes/turbos) |
| Niveau de financement, barrière en vigueur et valeur résiduelle | Séance à nuit | Relier l’évolution du niveau de désactivation et les modalités de règlement aux caractéristiques de la souche exacte. | [HSBC](https://www.hsbc-zertifikate.de/home/faq/Knock-out-Produkte.html) · [Documents émetteur HSBC](https://www.hsbc-zertifikate.de/home/werbehinweise) |
| Cotation acheteur/vendeur, horaires et exécutions du produit | Tick à séance | Rapprocher fourchette horodatée de l’instrument, place de négociation, coûts communiqués par le courtier et prix effectif d’une éventuelle exécution. Le portail public documente les règles. | [Horaires du courtier](https://support.traderepublic.com/fr-fr/2483-When-are-the-trading-hours) · [Relevé de coûts du courtier](https://support.traderepublic.com/fr-fr/809-What-is-the-ex_post-cost-information) · [Documents émetteur HSBC](https://www.hsbc-zertifikate.de/home/werbehinweise) |
| Journal OR Quant-Trade, fenêtres CPI/FOMC et variables de taux | Annonce à séance | Retrouver les références, fenêtres et jeux d’observations déjà examinés dans le projet pour situer une ressource supplémentaire. | [Journal OR](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md) · [Journal OR macro](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md#L100) |
| Journal OR Quant-Trade, GVZ, EWMA, excursions et barrières synthétiques | Intrajournalier à plusieurs jours | Retrouver les définitions, points de comparaison et contrôles historiques du projet pour savoir comment une probabilité avait été mesurée. | [Journal OR volatilité](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md#L119) · [Journal OR barrières](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md#L133) |
| Rejeu conjoint du sous-jacent et du produit | Tick à échéance | Identifier les deux historiques à synchroniser pour distinguer mouvement de l’or, contact avec le niveau officiel et prix observable du turbo. | [NautilusTrader](https://nautilustrader.io/docs/latest/concepts/backtesting/) · [Journal OR barrières](https://github.com/fahimahmedb/Quant-Trade/blob/f492ea969fc40dbea8eb01d0214ac056089e4697/research/edge_lab/research_seeds/gold_xauusd_fomc_session_transmission_l0.md#L133) |

## Complément Owner — LuxAlgo (11 décembre 2026)

Les 117 entrées originales et leurs 13 rubriques restent la référence de départ d'Astra. Ce complément ajoute une famille de sources et sept scripts candidats, sans modifier le comptage historique ni présumer leur validation.

| Script officiel | Apport candidat | Source |
|---|---|---|
| Smart Money Concepts | Structures BOS/CHoCH, zones et pivots | [TradingView](https://www.tradingview.com/script/CnB3fSph-Smart-Money-Concepts-SMC-LuxAlgo/) |
| Market Structure with Inducements & Sweeps | Détection de franchissements et réintégrations de niveaux | [TradingView](https://fr.tradingview.com/script/kMDlPZuz-Market-Structure-with-Inducements-Sweeps-LuxAlgo/) |
| Liquidity Pools | Zones estimées à partir des mèches et visites de prix | [TradingView](https://www.tradingview.com/script/yXJBwibN-Liquidity-Pools-LuxAlgo/) |
| Market Structure Break & OB Probability Toolkit | Ruptures de structure et filtres de zones | [TradingView](https://www.tradingview.com/script/ObcbP092-Market-Structure-Break-OB-Probability-Toolkit-LuxAlgo/) |
| Liquidity Structure & Order Flow | Distribution d'activité et approximation de déséquilibres | [TradingView](https://www.tradingview.com/script/FjoX7GeT-Liquidity-Structure-Order-Flow-LuxAlgo/) |
| Liquidity Delta Profiler | Zones de liquidité et delta estimé | [TradingView](https://www.tradingview.com/script/irBBNoEe-Liquidity-Delta-Profiler-LuxAlgo/) |
| Market Structure Targets Model | Objectifs conditionnés aux ruptures de structure | [TradingView](https://www.tradingview.com/script/VXkA7ioE-Market-Structure-Targets-Model-LuxAlgo/) |

[Catalogue open-source LuxAlgo](https://www.luxalgo.com/oss/). Statut des sept pages : publication open-source indiquée par TradingView ; code exact, licence applicable et exécution non vérifiés. Avant réutilisation, contrôler la disponibilité du signal à la clôture, la confirmation des pivots, le repainting, la distinction entre volume estimé et transactions COMEX, et les conditions de republication. Tester l'incrément net face à un modèle simple, aux délais et à l'abstention. Aucun signal qualifié ni code tiers importé. Voir journal OR canonique pour les résultats d'expérience et la décision.

## Mandat Owner — couverture exhaustive, interactions et attribution (11 décembre 2026)

Objectif : exploiter toutes les ressources Astra au moins une fois de manière ordonnée, sans présumer que leur effet isolé vaut leur effet conjoint. Une ressource négative seule peut être utile comme filtre, interaction, variable de risque ou condition de régime; une ressource positive seule peut devenir redondante, instable ou nuisible en combinaison. Distinguer ressources, variables mesurées, algorithmes et outils. Ne pas imposer un backtest directionnel à un calendrier, un manuel, une spécification contractuelle ou un outil de simulation.

### Compteur initial réconcilié

Base : inventaire historique 117 entrées / 13 rubriques, blob 2da486debd91606d06035ca2e647a17216df009d; journal relu au HEAD a8d2e46137578a2691e4df598ecaf14717692ab9, blob a479f14285b3f1111efa180107e131ca01180dc6. IDs stables A001–A117 dans l'ordre des fiches originales; LuxAlgo L01–L07 en supplément, non fusionné avec le dénominateur historique.

Statuts exclusifs de triage documentaire, non qualification :
- E = au moins une composante a un calcul, replay, contrôle exécuté ou réutilisation expérimentale attesté dans le journal; couverture souvent partielle, pas nécessairement de la source nominale exacte.
- C = rôle ou documentation examinés dans les traces existantes; aucun test propre attesté; ne signifie pas que chaque lien a été ouvert.
- B = dépendance de données, droits ou contrat non résolue; motif explicite, l'échec d'une acquisition individuelle n'est pas forcément prouvé.
- P = inventorié, pas de traitement spécifique attesté; à parcourir.
- Les statuts ne mesurent ni qualification, ni rentabilité, ni achèvement du passage intégral. Pour chaque future clôture de première passe, ajouter dans ce tableau ou le journal une trace spécifique à l'ID : source/version, test réellement exécuté ou justification d'usage documentaire, dépendance ou prochaine action, résultats et limite. Une composante restante dans E/C doit être indiquée; ne pas confondre triage avec exploitation complète.

Totaux E=44, C=27, B=26, P=20, somme=117; couverture avec trace expérimentale au moins partielle 44/117 (37,61%); trace expérimentale ou documentaire 71/117 (60,68%); triage avec disposition E/C/B 97/117 (82,91%); première passe complète non démontrée. LuxAlgo L01–L07 = sept candidats, 0/7 exécutés. Ensemble élargi 124 fiches, 44/124 avec trace expérimentale au moins partielle. Aucun avantage économique robuste nouvellement qualifié.

| Rubrique | E | C | B | P | Total |
|---|---:|---:|---:|---:|---:|
| Prix de l’or, places et séances | 1 | 4 | 0 | 4 | 9 |
| Annonces, consensus et surprises | 3 | 6 | 1 | 3 | 13 |
| Taux, devises et marchés liés | 9 | 0 | 0 | 3 | 12 |
| Analyse technique des prix | 9 | 0 | 1 | 0 | 10 |
| Volumes, carnet d’ordres et microstructure | 0 | 0 | 8 | 1 | 9 |
| Options or et volatilité implicite | 2 | 0 | 6 | 0 | 8 |
| Courbe des futures, portage et positionnement | 2 | 1 | 1 | 4 | 8 |
| ETF, banques centrales et marché physique | 1 | 7 | 0 | 1 | 9 |
| Actualités, régimes et familles de stratégies | 5 | 2 | 1 | 1 | 9 |
| Méthodes quantitatives et mesure du risque | 9 | 0 | 1 | 0 | 10 |
| Outils de données, de graphiques et de simulation | 1 | 0 | 3 | 3 | 7 |
| Cours de master et de doctorat, articles et réplications | 0 | 7 | 0 | 0 | 7 |
| Produit à barrière, exécution et ressources internes Quant-Trade | 2 | 0 | 4 | 0 | 6 |

### Registre ligne par ligne (état courant; voir dernier checkpoint)

| ID Astra | Ressource | Statut | Trace / limite |
|---|---|---|---|
| A001 | COMEX Gold Futures (GC) | C | Spécifications et références de place documentées; pas de série empirique propre |
| A002 | LBMA Gold Price AM et PM | C | Spécifications et références de place documentées; pas de série empirique propre |
| A003 | Dukascopy XAU/USD | E | Prix spot et contrôles de source; replays minute et journaliers |
| A004 | Shanghai Gold Exchange (SGE) | C | Spécifications et références de place documentées; pas de série empirique propre |
| A005 | Shanghai Futures Exchange, future or AU et horaires officiels | C | Spécifications et références de place documentées; pas de série empirique propre |
| A006 | MCX Gold, Inde | C | MCX official GOLD contract quote: trading unit 1kg and quoted 10g; USD/oz conversion defined; historical synchronized prices pending; journal OR 2026-12-11 TPO/attribution/RSI. |
| A007 | JPX / Osaka Exchange Gold Standard Futures | C | JPX specs 1kg, JPY/gram, day/night sessions; synchronized series pending; journal OR 2026-12-11 financement/crédit/pétrole. |
| A008 | World Gold Council, volumes mondiaux de négoce | C | WGC volume methodology: OTC estimates, revisions, counting differences and publication lag; no replay; journal OR 2026-12-11 financement/crédit/pétrole. |
| A009 | Règlement quotidien du contrat GC | C | CME SER-9637 original PDF p2: settlement 13:29–13:30 ET; no GC intraday replay; journal OR 2026-12-11 financement/crédit/pétrole. |
| A010 | Federal Reserve, calendrier FOMC, communiqués, projections et conférences | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A011 | CME FedWatch, futures Fed Funds | C | Sources macro identifiées et rôles documentés; pas de replay propre certifié |
| A012 | Atlanta Fed Market Probability Tracker | C | Atlanta Fed SOFR option-implied distribution; historical vintages not acquired; journal OR 2026-12-11 financement/crédit/pétrole. |
| A013 | BLS, Consumer Price Index | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A014 | BLS, Employment Situation | C | Sources macro identifiées et rôles documentés; pas de replay propre certifié |
| A015 | BEA, Personal Income and Outlays et PIB | C | Sources macro identifiées et rôles documentés; pas de replay propre certifié |
| A016 | Cleveland Fed Inflation Nowcasting | C | Sources macro identifiées et rôles documentés; pas de replay propre certifié |
| A017 | Reuters Polls, consensus macro | B | Consensus historique certifié, actualités horodatées ou droits d'accès non établis |
| A018 | San Francisco Fed, U.S. Monetary Policy Event-Study Database | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A019 | TreasuryDirect, adjudications des Treasuries | C | Sources macro identifiées et rôles documentés; pas de replay propre certifié |
| A020 | ALFRED, versions historiques des séries | C | Sources macro identifiées et rôles documentés; pas de replay propre certifié |
| A021 | National Bureau of Statistics of China | C | NBS 2026 release calendar verified; historical surprises/replay pending; journal OR 2026-12-11 financement/crédit/pétrole. |
| A022 | Décisions de la BCE et cours de l’euro | C | ECB decisions and conference clocks verified; historical clock/surprise replay pending; journal OR 2026-12-11 financement/crédit/pétrole. |
| A023 | Taux réel américain à 10 ans, FRED DFII10 | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A024 | Taux américain à 2 ans et futures sur Treasuries | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A025 | Inflation anticipée, point mort à 10 ans et taux à terme 5 ans dans 5 ans | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A026 | ICE U.S. Dollar Index (DXY) | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A027 | Indice large du dollar de la Fed, DTWEXBGS | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A028 | EUR/USD, USD/CNH et autres paires de comparaison | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A029 | SOFR et marchés du financement en dollars | E | SOFR mirror 2156 rows, direction/interaction and corrected excursion risk tests executed; OFR repo and policy-rate-adjusted stress pending; journal OR 2026-12-11 financement/crédit/pétrole. |
| A030 | VIX actions et MOVE obligataire | E | Volatilité et métaux liés; composantes seulement (MOVE/GDX non testés) |
| A031 | Spread de crédit haut rendement et indice de stress OFR | E | HY OAS mirror 909 rows, direction and corrected risk tests executed; OFR FSI pending; journal OR 2026-12-11 financement/crédit/pétrole. |
| A032 | Ratio or/argent et actions minières aurifères GDX | E | Volatilité et métaux liés; composantes seulement (MOVE/GDX non testés) |
| A033 | Pétrole WTI et Brent, séries EIA | E | WTI/Brent raw spot prices, lagged direction and interaction/ablation tests executed; PIT not certified; journal OR 2026-12-11 financement/crédit/pétrole. |
| A034 | Courbe des futures SOFR et swaps de taux au jour le jour (OIS) | E | Événements CPI/FOMC, surprises et taux; replays V4/V5; accès PIT incomplet |
| A035 | Structure des prix et analyse multi-unités de temps | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A036 | Moyennes mobiles SMA/EMA et MACD | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A037 | Momentum, ROC, RSI et oscillateur stochastique | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A038 | ADX et indicateurs directionnels +DI/−DI | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A039 | True Range, ATR et ATR normalisé | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A040 | Bandes de Bollinger et canaux de volatilité | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A041 | Cassures de range et canaux de Donchian | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A042 | Range d’ouverture et niveaux de séance | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A043 | Bougies OHLC, amplitude du corps et mèches | E | Règles techniques et excursions; tests 2023–26 et contre-épreuves 2006–25, variantes partielles |
| A044 | VWAP de séance et VWAP ancré | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A045 | Carnet COMEX et meilleures limites acheteur/vendeur | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A046 | Transactions horodatées et sens d’agression disponible | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A047 | Footprint et Numbers Bars | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A048 | Delta de volume cumulé (CVD) | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A049 | Volume Profile, point de contrôle et zones de valeur | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A050 | Market Profile / Time Price Opportunity (TPO) | E | TPO approximate on 33991 H1 bars, 1268 eligible daily origins, POC/structure direction and risk tests; no actual transaction profile; journal OR 2026-12-11 TPO/attribution/RSI. |
| A051 | Bookmap, carte de liquidité | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A052 | Volume relatif par heure et par séance | E | GC H1 TopstepX-derived mirror, 2025 quarantined, 2026 3h nonoverlap volume and seasonality experiments executed; unknown contract/roll and clock, no order book; journal OR 2026-12-11 COT/GLD/GC. |
| A053 | Mesures de découverte des prix et d’avance entre places | B | Hourly contemporaneous GC/spot correlation diagnostic executed; exact contract, synchronized trade/BBO and subhour price-discovery dataset still missing; journal OR 2026-12-11 COT/GLD/GC. |
| A054 | Cboe Gold ETF Volatility Index (GVZ) | E | GVZ/variance réalisée; replays et scores de risque, pas prime de variance tradée |
| A055 | CME Gold CVOL (GCVL), UpVar, DownVar et skew | B | Historique options détaillé et CVOL asymétrique non acquis |
| A056 | Options hebdomadaires or et calendrier d’expiration CME | B | Historique options détaillé et CVOL asymétrique non acquis |
| A057 | Chaîne d’options, volatilités par strike et par échéance | B | Historique options détaillé et CVOL asymétrique non acquis |
| A058 | Straddle à la monnaie et amplitude implicite | B | Historique options détaillé et CVOL asymétrique non acquis |
| A059 | Grecs des options et positions ouvertes par strike | B | Historique options détaillé et CVOL asymétrique non acquis |
| A060 | Écart entre volatilité implicite et réalisée | E | GVZ/variance réalisée; replays et scores de risque, pas prime de variance tradée |
| A061 | Risk reversal à 25 delta | B | Historique options détaillé et CVOL asymétrique non acquis |
| A062 | Courbe GC, écarts entre échéances et roulement | C | CME SER-9637 active-month roll schedule incl October checked; actual curve history pending; journal OR 2026-12-11 financement/crédit/pétrole. |
| A063 | Base Londres–COMEX et exchange for physical (EFP) | C | LBMA OTC guide and CME EFP documentation inspected: settlement, rates, transport, purity and taxes; true EFP transactions not acquired; journal OR 2026-12-11 TPO/attribution/RSI. |
| A064 | Forwards, swaps et prêts d’or de gré à gré | C | LBMA forward/lease/swap conventions and ACT/360 numerical example checked; historical metal-rate curve pending; journal OR 2026-12-11 TPO/attribution/RSI. |
| A065 | Volumes et intérêt ouvert GC par échéance | B | GC hourly volume candidate read and challenged; per-expiry contract ID and OI missing, 2025 quarantine; no actual curve or per-contract OI series; journal OR 2026-12-11 COT/GLD/GC. |
| A066 | CFTC Commitments of Traders désagrégé | E | COT net/OI, 4-report change and OI combined with GLD/macro on 719 weeks; two lags and paired bootstrap, negative robust forecast result; journal OR 2026-12-11 COT/GLD/GC. |
| A067 | CFTC Bank Participation Report | E | 25 official monthly CFTC BPR futures reports Dec24–Dec26 extracted; US/non-US totals and percentages reconciled; 13 OI matches COT; exploratory 18-window replay executed, options and earlier archive pending; journal OR 2026-12-11 Shanghai/China/BPR. |
| A068 | Marges initiales et de maintenance du future or | E | COT et marges; replays et études appariées, pas causalité |
| A069 | Règles de roulement et de pondération BCOM et S&P GSCI | C | Références physiques, flux et rééquilibrages documentaires; pas de test de la série spécifique |
| A070 | Flux des ETF adossés à l’or par région | C | Références physiques, flux et rééquilibrages documentaires; pas de test de la série spécifique |
| A071 | SPDR Gold Shares (GLD) et iShares Gold Trust (IAU) | E | GLD physical tonnes and macro attribution on 719 weeks, plus lagged COT/GLD interactions; not USD flow, IAU excluded, PIT not certified; journal OR 2026-12-11 COT/GLD/GC. |
| A072 | Réserves d’or des banques centrales | E | 101 monthly China SAFE physical reserve observations; all 12 months 2025 match official table; valuation negative-control, 83-month attribution/prediction and Shanghai interaction executed; other countries/global and PIT pending; journal OR 2026-12-11 Shanghai/China/BPR. |
| A073 | Primes et décotes du physique en Chine et en Inde | E | 2658 Shanghai Au99.99 closes, 2633 FX observations; asynchronous price differential proxy tested on 425 common weeks and 82 common months with China reserves; no synchronized actual premium, India untested; journal OR 2026-12-11 Shanghai/China/BPR. |
| A074 | COMEX, stocks d’or et avis de livraison | C | Références physiques, flux et rééquilibrages documentaires; pas de test de la série spécifique |
| A075 | Stocks en coffres et compensation à Londres | E | 107 monthly primary LBMA vault quantities Jan2018–Nov2026 and 25 monthly clearing observations; overlapping PDF values reconciled; historical release-delay failure corrected and models/GLD interactions replayed on 81 common monthly origins; third source recent rule extension, no qualified incremental edge; not free float or order flow; journal OR 2026-12-11 London/Perth. |
| A076 | Flux transfrontaliers suisses et retraits de Shanghai | C | Références physiques, flux et rééquilibrages documentaires; pas de test de la série spécifique |
| A077 | Bijouterie, lingots, pièces et demande technologique | E | 26 official Perth Mint monthly gold/silver minted-product sales observations Oct2024–Nov2026, 22 common lagged monthly origins with vault interaction and lag sensitivity; no robust result; single-mint retail proxy only, global jewellery and technology demand remain untested; journal OR 2026-12-11 London/Perth. |
| A078 | Production minière, recyclage et couvertures des producteurs | C | WGC 2010+ quarterly/annual supply series documented; official XLSX inaccessible via web and direct download; empirical history pending; journal OR 2026-12-11 TPO/attribution/RSI. |
| A079 | Dépêches financières horodatées et annonces officielles | B | Consensus historique certifié, actualités horodatées ou droits d'accès non établis |
| A080 | Indice de risque géopolitique et stress financier | E | GPR officiel; OFR non testé |
| A081 | Attribution des variations de l’or avec GRAM et la Fed de Chicago | E | 842-week group Shapley attribution and 719-week GLD incremental R² extension; lagged forward models and interactions adverse, not GRAM replication; journal OR 2026-12-11 COT/GLD/GC. |
| A082 | Qaurum et travaux de la BCE sur le rôle de l’or dans les réserves | C | Modèles d'attribution/scénarios WGC documentés, pas de réplication |
| A083 | Prévisions des analystes de l’or, enquête annuelle LBMA | C | LBMA annual forecasts and archive verified; numerical dispersion/replay pending; journal OR 2026-12-11 financement/crédit/pétrole. |
| A084 | Suivi de tendance et momentum temporel | E | Momentum, annonces, séances, or/argent; tests historiques |
| A085 | Poursuite ou retour du prix après une surprise macroéconomique | E | Momentum, annonces, séances, or/argent; tests historiques |
| A086 | Profils horaires et chevauchement des séances | E | Momentum, annonces, séances, or/argent; tests historiques |
| A087 | Valeur relative or/argent et retour vers une relation estimée | E | Momentum, annonces, séances, or/argent; tests historiques |
| A088 | Volatilité réalisée, variation bipuissance, sauts et pré-moyennage | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A089 | EWMA, GARCH et HAR-RV | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A090 | Régression quantile et excursions favorables ou défavorables | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A091 | Valeurs extrêmes, dépassements de seuil et loi de Pareto généralisée | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A092 | Premier passage, simulation de trajectoires et options à barrière | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A093 | Cointégration, VECM et découverte des prix | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A094 | Modèles de régime et corrélations conditionnelles | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A095 | Études d’événements à horodatage précis | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A096 | Validation chronologique, bootstrap par blocs et correction pour essais multiples | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A097 | Calibration des probabilités, diagramme de fiabilité et score de Brier | E | Volatilité réalisée/HAR/EWMA/GARCH, quantiles empiriques (pas régression quantile complète), POT, premier passage, régimes partiels, études événements, bootstrap et Brier |
| A098 | CME DataMine, Databento GLBX.MDP3 et LSEG Tick History | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A099 | Bloomberg Terminal et CME QuikStrike | B | Historique options détaillé et CVOL asymétrique non acquis |
| A100 | Pine Script et TA-Lib | E | Pine confirmation/repainting reviewed; official Wilder RSI formula independently implemented, 5 fixtures and 4992 common-date countercheck executed; native TA-Lib absent; journal OR 2026-12-11 TPO/attribution/RSI. |
| A101 | Sierra Chart et Bookmap | B | GC transactions/BBO/depth manquants; proxies spot ne comptent pas comme GC |
| A102 | Calendriers de marché, fuseaux et séances partielles | E | Contrôles horaires/DST et réutilisation des journaux internes |
| A103 | DuckDB et fichiers Parquet horodatés | B | DuckDB/Parquet timestamp documentation inspected; local importlib duckdb and pyarrow absent; no integration or runtime execution; journal OR 2026-12-11 TPO/attribution/RSI. |
| A104 | Simulation événementielle avec NautilusTrader | B | NautilusTrader backtest/API event timing documentation inspected; local nautilus_trader package absent; no engine replay; journal OR 2026-12-11 TPO/attribution/RSI. |
| A105 | MIT Sloan 15.401, supports sur les forwards et futures | C | Ressources de formation, articles et méthodes repérés ou utilisés comme inspiration; pas de cursus/réplication intégral |
| A106 | Dauphine-PSL, master 203 Financial Markets | C | Ressources de formation, articles et méthodes repérés ou utilisés comme inspiration; pas de cursus/réplication intégral |
| A107 | Duke ECON 883, économétrie des données à haute fréquence | C | Ressources de formation, articles et méthodes repérés ou utilisés comme inspiration; pas de cursus/réplication intégral |
| A108 | Oxford Mathematical and Computational Finance et Princeton ORFE | C | Ressources de formation, articles et méthodes repérés ou utilisés comme inspiration; pas de cursus/réplication intégral |
| A109 | Mini-cours doctoral de microstructure de Kyle et manuel de praticien de Larry Harris | C | Ressources de formation, articles et méthodes repérés ou utilisés comme inspiration; pas de cursus/réplication intégral |
| A110 | NYU Stern, page de réplication de Joel Hasbrouck | C | Ressources de formation, articles et méthodes repérés ou utilisés comme inspiration; pas de cursus/réplication intégral |
| A111 | Articles empiriques sur l’or à Londres, New York et Shanghai | C | Ressources de formation, articles et méthodes repérés ou utilisés comme inspiration; pas de cursus/réplication intégral |
| A112 | Conditions définitives et document d’informations clés du turbo | B | Termes exacts et cotations du turbo non acquis; simulations synthétiques ne suffisent pas |
| A113 | Niveau de financement, barrière en vigueur et valeur résiduelle | B | Termes exacts et cotations du turbo non acquis; simulations synthétiques ne suffisent pas |
| A114 | Cotation acheteur/vendeur, horaires et exécutions du produit | B | Termes exacts et cotations du turbo non acquis; simulations synthétiques ne suffisent pas |
| A115 | Journal OR Quant-Trade, fenêtres CPI/FOMC et variables de taux | E | Contrôles horaires/DST et réutilisation des journaux internes |
| A116 | Journal OR Quant-Trade, GVZ, EWMA, excursions et barrières synthétiques | E | Contrôles horaires/DST et réutilisation des journaux internes |
| A117 | Rejeu conjoint du sous-jacent et du produit | B | Termes exacts et cotations du turbo non acquis; simulations synthétiques ne suffisent pas |

### Séquence de recherche obligatoire

1. **Passe 1 — couverture** : suivre les ID et les dépendances, prioriser P puis B actionnables, combler les composantes non étudiées dans E/C. Pour chaque ressource, décider : donnée mesurable, méthode, contexte, outil ou condition contractuelle; inspecter la source et le droit d'accès, horodatage réel de disponibilité, fréquence, qualité et couverture. Réutiliser les expériences déjà attestées, sans les répéter. Pour une ressource de données accessible, construire un indicateur simple et comparer à une référence sur un horizon approprié; pour une méthode ou un outil, contrôler une application utile; pour un document, vérifier sa contribution à la décision; sinon BLOCK/UNKNOWN/PARK explicite. P→E/C/B seulement sur trace spécifique. Les cas E restent éligibles aux interactions, même si leurs règles isolées sont PARK.
2. **Passe 2 — base commune par horizon** : groupe de variables disponible réellement à l'instant t, version et horloge; horizons minute/5–15 min, 1–6h, séance/nuit, 1/5 jours, semaines/mois à traiter séparément. Pas de forward fill d'une information future, de jointure sur date de rapport au lieu de date de publication, d'utilisation des pivots LuxAlgo avant confirmation, ni de prix absolu GetData en quarantaine. Modèles simples prix/abstention et EWMA/GVZ selon cible. Séparer cible direction/rendement futur, excursions/barrière, exécution et payoff net. Comparer les modèles sur mêmes origines et mêmes observations; publier exclusions et disponibilité, tester dégradation en cas de donnée manquante. Les ressources lentes sont contexte/régime et non signal minute instantané.
3. **Passe 3 — interactions hiérarchiques** : familles initiales proposées (à ajuster seulement pour disponibilité et sens économique, avant lecture des résultats): prix/structure LuxAlgo; taux/dollar et surprises; volatilité/risque; flux/positionnement/marges; microstructure/liquidité; physique/places/portage; stress/géopolitique. Outils et contrats encadrent les tests plutôt que compter comme variables. Comparer baseline, baseline+une famille (add-one), toutes les familles admissibles, puis modèle complet moins chaque famille (leave-one-out); comparer sur échantillons identiques. Tester ensuite interactions à deux familles préjustifiées (p.ex. surprise macro × liquidité; structure LuxAlgo × volatilité; marge × positionnement/OI; taux réels × dollar; GPR × stress de financement); retenir effets principaux lors du test d'interaction, même si effet isolé nul. Tester non-linéarités/régimes par interaction explicite, puis modèle régularisé si taille d'échantillon suffisante. Ne pas éliminer une variable uniquement pour perte directionnelle isolée; distinguer effet marginal, conditionnel, redondance et complémentarité. Pas de recherche exhaustive des 6 786 paires ni 260 130 triples bruts de 117 entrées (la plupart ne sont pas des variables indépendantes); 7 familles donnent 21 paires au maximum avant restrictions d'horizon et accès, sans prétendre que chacune est justifiée.
4. **Passe 4 — attribution économétrique** (idée Owner à conserver) : deux études séparées. A) expliquer ex post un rendement positif ou négatif avec facteurs contemporains observés et résidu explicite; modèle de rendements/log-différences, coefficients standardisés, erreurs robustes à autocorrélation/hétéroscédasticité, R² incrémental/partiel, contributions signées par observation (beta×variation du facteur), stabilité par régime/horizon et colinéarité (VIF/corrélations); ne pas interpréter association comme causalité. Variables corrélées : attribution groupée, décomposition de contribution ou Shapley conditionnel/groupé comme description du modèle, avec incertitude et ordre de référence; pas de double comptage. B) anticiper ex ante la hausse et le rendement futur sur variables réellement connues avant l'entrée; régression de rendement/régression logistique pour probabilité de hausse, modèles régularisés et non-linéaires uniquement si justifiés; ablation et permutation par blocs sur échantillon ultérieur, comparer stabilité, Brier/logloss direction, MAE/RMSE et calibration des excursions, et surtout gain net vs baseline/no-trade. Importance de prédiction hors échantillon distincte de contribution explicative ex post. Ne pas sélectionner exclusivement les hausses réalisées pour calibrer un modèle de probabilité de hausse; inclure baisses et abstentions. Une variable dominante pour expliquer hier n'est pas nécessairement un bon prédicteur demain. Pour causalité : design événementiel/identification séparé, hypothèses explicites, sinon UNKNOWN.
5. **Passe 5 — validation et décision** : protocole de test fixé avant nouvelles observations sous gouvernance existante; walk-forward, splits chronologiques, purge des labels chevauchants et embargo approprié, réglages/standardisation uniquement calibration, évaluation finale non réutilisée pour sélection. Registre du nombre d'essais et familles de tests, correction multiple ou contrôle FDR approprié, bootstrap par blocs/épisodes, stress spreads/délai/financement/FX, analyse de stabilité, comparaison prix/abstention. Résultat positif sur période exposée = découverte, non validation. Ne pas promouvoir sans données produit/horaires/cotations et admission distincte. Tous les résultats négatifs conservés; pas de retuning infini. La première passe ne doit pas être bloquée globalement par COMEX/options; combinaisons faisables en parallèle logique mais sans substituer un proxy non identifié.

### Prochaine action

Traiter les 20 P et les composantes encore ouvertes, puis débloquer au cas par cas les 26 B; démarrer les tests combinés sur jeux compatibles déjà accessibles après définition de la matrice et des cibles. LuxAlgo : inspecter les sept codes/licences et causalité des signaux; aucune importation sans droit. Maintenir les compteurs E/C/B/P et la couverture des sous-composantes à chaque checkpoint; préciser ce qui a réellement été exécuté. Priorité scientifique : qualité temporelle, familles complémentaires et attribution ex ante/ex post, plutôt qu'ajout aléatoire d'indicateurs. Mandat documentaire de recherche, pas d'admission, de promotion, de trading ou de capital. Mémoire sur les deux fichiers OR existants uniquement.

### Boucle d'autocorrection Owner — permanente, à chaque session

Appliquer à la séquence des cinq passes ci-dessus, sans nouveau routeur ni nouveau registre. Objectif : davantage de ressources effectivement traitées et de décisions fiables par session, pas simplement plus d'appels ou de temps.
1. **Reconcile** : lire HEAD et les deux blobs actuels; comparer uniquement si conflit ou changement matériel; repérer P/B et sous-composantes restantes. Réutiliser preuves et tests existants; ne pas relancer un test négatif sans nouvelle hypothèse, donnée ou contradiction.
2. **Batch** : regrouper les ressources par dépendance de données, horizon et hypothèse; charger une fois un panel par lot quand le runtime le permet, vérifier schéma/chronologie/horloge/licence, puis exécuter baselines, add-one, ablations et interactions préspécifiées sur les mêmes origines. Ne pas traiter des outils/documentations comme variables. Appels indépendants regroupés seulement lorsque la fiabilité et les permissions le permettent; écritures sur même fichier séquentielles avec SHA courant. En cas d'échec, isoler la dépendance et réduire le lot; préférer source/métadonnées existantes avant de deviner des chemins.
3. **Challenge** : avant fit vérifier taille, classes, variation, manque, colinéarité, chevauchement des cibles et disponibilité avant décision. Après fit contrôler référence nulle, coût, contre-exemple et robustesse au délai. Une comparaison de retards doit utiliser des origines communes pour attribuer un effet au retard. Les cas FAIL restent inscrits, ne pas maquiller une sortie dégénérée comme succès.
4. **Correction minimale et vérification** : si défaut matériel, corriger la cause et réexécuter le test concerné; éviter la répétition du reste. Exemple exécuté aujourd'hui : classifieur de KO quotidien sans événement positif en calibration → rejet; distribution des excursions normalisées EWMA et seuils 1/2/4,0625% à 1/5 jours, origines communes aux deux délais, bootstrap apparié. Résultat adverse conservé. Si la correction ne change pas la décision, PARK/UNKNOWN plutôt que sur-audit. Toute modification guidée par les résultats est exploratoire, pas validation indépendante.
5. **Checkpoint mesurable** : indiquer ce qui est nouveau (ID déplacés, données réellement lues avec SHA, expériences exécutées, corrections, verdict, inconnues); compter séparément inventorié, partiellement expérimenté E, documentaire C, bloqué B, non traité P, et LuxAlgo. Ne pas appeler E une couverture intégrale. Actualiser le tableau existant et le journal; relire les blobs après écriture; préserver les travaux concurrents. Prochaine action précise, poursuivre les lots réalisables sans demande de confirmation non bloquante. Limites de session : aucune garantie d'exécution continue; reprise depuis le dernier checkpoint, non depuis une reconstruction.

### Checkpoint courant — financement/crédit/pétrole et documentation

Journal OR commit f57ca615f8fbf291ec08e071d73a328d169b918b, blob aa3e504da1a1c14dc4886b424aa11e8dc5210435. Trois P→E (A029, A031, A033), neuf P→C (A007, A008, A009, A012, A021, A022, A062, A067, A083). A006 page ouverte mais spécification pertinente non confirmée, reste P. E=47, C=36, B=26, P=8, total 117. E=40,17%, E+C=83/117=70,94%, disposition E/C/B=109/117=93,16%. Dénominateur historique inchangé; L01–L07 0/7 exécutés; ensemble élargi 47/124=37,90%. Les tableaux et chiffres précédents sont le checkpoint initial, celui-ci est le courant; lignes individuelles mises à jour. Pas de nouvelle qualification ni code modifié. Restent P A006, A050, A063, A064, A078, A100, A103, A104. Priorité : ces huit entrées et dépendances B actionnables; traiter LuxAlgo via code/licence/confirmation des signaux; ne pas perdre l'attribution économétrique et les autres interactions prévues. 

### Checkpoint courant — tri initial complet, structure, attribution et RSI

Journal OR commit 3f678a7a57d2780093cbe89cd1eee8ec305f5678, blob 8f8363ebe120ffc44a24bfd5928bdc8193a15e6e. Huit anciennes P traitées avec preuve de décision: A050/A100 P→E; A006/A063/A064/A078 P→C; A103/A104 P→B (runtime local absent). A081 C→E (attribution indépendante, pas réplication GRAM). Compteur courant E=50 C=39 B=28 P=0 =117. E=42,74%; E+C=89/117=76,07%; disposition E/C/B=117/117. La première passe de triage est terminée, PAS l'exploitation scientifique complète: sous-composantes encore ouvertes, 28 B et 39 C sans expérience propre, E souvent partiels. LuxAlgo L01 source miroir inspectée (CC BY-NC-SA, version officielle non vérifiée), L04 description officielle inspectée, L02/L03/L05/L06/L07 accès exact non résolu; 0/7 algorithmes exacts exécutés. Proxy générique de pivots/structure et TPO testé, ne pas compter comme parité LuxAlgo. Périmètre élargi 50/124=40,32% avec trace expérimentale au moins partielle.
Autocorrection exécutée: 1) TPO utilise uniquement fenêtre antérieure et pivots confirmés; pas de point de contrôle tiré de données futures, pas de prétention carnet COMEX; 2) pour l'attribution, origines identiques aux deux lags, groupes et résidu explicites, Shapley R² conserve identité, ne pas confondre R² et gain; 3) RSI simple précédent distingué de Wilder, 5 fixtures puis 4992 dates sur mêmes archives, décision économique inchangée; 4) éviter nouvelles installations sans besoin immédiat, isoler A103/A104; 5) la comparaison économique et prédictive doit rester distincte de l'attribution ex post. Résultats négatifs préservés.
Prochaine action: basculer du triage à l'exploitation de sous-composantes C/E et B actionnables. Priorité B à potentiel matériel: historiques GC par contrat avec horloge, transactions/volume/OI, options CVOL/skew et chaîne, données produit; chercher d'abord accès public vérifiable, pas d'achat ni import NC. En parallèle enrichir attribution avec variables de flux et positionnement publication-datées, puis interactions causalement disponibles et tests par horizon. Ne pas refaire les mêmes règles isolées négatives sans nouvelle donnée/hypothèse. Tenir à jour les statuts LuxAlgo individuellement; récupérer source exacte et licence via accès officiel ou provenance corroborée, exécuter confirmation/parité avant revendication. Aucun nouveau système de mémoire, changement code, admission ou trading.

### Checkpoint courant — flux/positionnement et volume GC

Journal OR commit b4c2c70ce63f24a0e4dbfba39f7c515a07b69825, blob 4883ab0c893cc80e844b6f1a780f28feb76574f9. A052 B→E partiel (volume horaire réellement expérimenté), A053/A065 restent B (identité des échéances, OI, carnet et horloge authentique manquants); A066/A071/A081 approfondis sans double comptage. E=51 C=39 B=27 P=0 =117, E=43,59%, E+C=90/117=76,92%, dispositions117/117; avec LuxAlgo 51/124=41,13%, 0/7 scripts exacts exécutés. Autocorrection : mêmes 719 origines pour lags et modèles COT/GLD, exclusion des retards CFTC connus, attribution contemporaine séparée; GC 2025 quarantainé (561 gaps>2%, faible corrélation, identité de contrat inconnue), test 2026 sur 106 fenêtres d'évaluation non chevauchantes; volume relatif corrigé pour saisonnalité horaire sur mêmes origines, résultat encore adverse. Aucune promotion; éviter retuning de ce petit panel. Nouvelle route candidate trading-commodity.com/download/gc/ (boutons CSV, fichiers non récupérés), FinzData (historique individuel payant, pas d'achat), CME CVOL sous licence. Priorité : données par échéance avec provenance et option history, ou séries physiques/banques centrales/positions bancaires vérifiables; traiter les sous-composantes non testées plutôt que répéter les tests négatifs. Aucun nouveau système, code ou capital.

### Checkpoint courant — Shanghai, réserves chinoises et positions bancaires

Journal OR commit 9617d5e2205a2904170de7faff37413f060c5aad, blob a4c5a724a7a53b469821812cdef44169de167947. A067/A072/A073 C→E partiels, quatre lots numériques exécutés (SGE hebdomadaire/risque; SAFE mensuel et contrôle quantité/valorisation; interaction mensuelle CN×SGE; BPR primaire et replay). E=54 C=36 B=27 P=0 =117; E=46,15%, E+C=90/117=76,92%, dispositions117/117; avec LuxAlgo 54/124=43,55%, scripts exacts 0/7 exécutés. Ne pas compter les nouveaux sous-tests comme de nouvelles entrées. Autocorrection : 1) fichiers globaux LBMA/IMF/COMEX non récupérés, recherche de séries physiques accessibles sans substituer valeur USD (R² mécanique .947/.946 contre .007/.007 pour quantités); 2) différentiel SGE asynchrone explicite, lags 7/14 et contrôle de qualité, pas de prime négociable revendiquée; 3) suppression de la condition inutile d'existence des réserves du mois prédit (extension récente jusqu'à juillet2026); 4) parseur BPR corrigé (format pipe), 25/25 totaux et pourcentages vérifiés et 13/13 OI historiques réconciliés. Limites : historiques globaux/Inde, vrais prix synchronisés, stocks COMEX/LBMA, données par échéance/options, millésimes point-in-time et LuxAlgo exact restent ouverts. Résultats négatifs conservés, aucune stratégie qualifiée. Priorité utile : exploiter accès HTML/texte primaire pour stocks et séries officielles longues (pas de réitération des liens XLSX inaccessibles sans nouveau moyen), étendre BPR uniquement si historique exploitable, nouvelles familles physiques et options; ne pas retuner les petits échantillons exposés. Pas de nouveau système, mutation du code ou capital.

### Checkpoint courant — coffres londoniens, compensation et ventes physiques Perth Mint

Journal OR commit 71762b44ab277fe2c48209f3608b14317291e7e7, blob ffa30b58f9d726d46282c12b889ff44835a70c61. A075/A077 C→E partiels. E=56 C=34 B=27 P=0 =117; E=47,86%, E+C=90/117=76,92%, dispositions117/117; avec LuxAlgo 56/124=45,16%, scripts exacts 0/7 exécutés. Reprise des travaux Shanghai/SAFE/BPR déjà présents au HEAD a079f324a5f045e683c31e505d578531468bad26, pas de duplication. Deux nouvelles familles étudiées: 107 mois de stocks LBMA et 25 de compensation (recoupement des PDF, screenshots indisponibles), 81 origines A/B pour modèle/GLD/interaction après correction du délai de publication historique et stress +1mois; 26 mois Perth Mint, 22 origines C pour ventes or/argent et interaction stocks. E ne signifie ni couverture complète ni validation. Autocorrection: fichiers bulk indisponibles→articles primaires, taux de variation calculés sur tonnes (anomalie de signe LBMA Nov26), délai M+5/M+3/M+2 par époque, mêmes origines pour les lags, excursion pleine fenêtre distinguée d'un KO effectivement exécuté. Aucun modèle additionnel robuste; conserver contexte physique, PARK spécifications testées. A070/A078 restent C: rapports WGC accessibles en HTML, panel historique de quantités/vintages non construit; ne pas assimiler valeurs USD à quantités ni revisions à données contemporaines. Prochaine action: panel trimestriel vintage WGC, flux ETF régionaux, commerce suisse, inventaires COMEX et options selon accès réel; LuxAlgo source/licence exactes toujours à résoudre. Code HEAD observé 8a7ee84a8e74f23f269e0a1a3d22f785f68fb415 différent de l'ancien checkpoint, aucune mutation de code par cette session. Pas de nouvelle architecture, admission ou capital.

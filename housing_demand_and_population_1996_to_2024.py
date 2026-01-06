# Comparison of Australia's Percentage Increase in Homes Built and Housing Demand for 1996 to 2024

# # Overall method
# First calculate the number of homes physically present in Australia in 1996 and 2024.
# Then calculate the number of households formed in 1996 and 2024, both with 1996 living arrangement propensities.
# This calculation is explained further in its section.
# Then calculate the percentage increases in household formation and housing stock.
# Then compare these increases, to determine whether housing requirement or home construction increased faster.

# # Step 1: Calculate the number of homes physically present in Australia, in 1996 and 2024.
# For the years 1996 and  2021, the number of dwellings is recorded in  the census, and this is the most accurate data source.
# These numbers refer to all physical stock, meaning they include both occupied and unoccupied homes.
# In both cases subtract dwellings of the types: Caravan, Cabin, houseboat, Improvised home, tent and sleepers out.
# As the goal of this calculation is to calculate whether we have sufficient permanent homes for our population.
# References
# 1996 https://www.abs.gov.au/census/find-census-data/community-profiles/1996/0 (See table B14 of community profiles)
# Note that for 1996 "Caravan, cabin, houseboat" are lumped into a single figure, which is why two terms are subtracted
# from the 1996 total, whereas three are subtracted from the 2021 total
# 2021: https://www.abs.gov.au/statistics/people/housing/housing-census/2021/Housing%20data%20summary.xlsx (see table 2)
census_housing_totals = {1996: 7175237 - 98076 - 15146,
                         2021: 10852208 - 58155	- 29369 - 11604}

quarterly_gross_dwellings_completed_2021 = {"Mar-2021": 39051, "Jun-2021": 47552, "Sep-2021": 45601, "Dec-2021": 46356}
quarterly_gross_dwellings_completed_2022 = {"Mar-2022": 36951, "Jun-2022": 43896,"Sep-2022": 45389, "Dec-2022": 47694}
quarterly_gross_dwellings_completed_2023 = {"Mar-2023": 38678, "Jun-2023": 42314, "Sep-2023": 45257, "Dec-2023": 49836}

# Demolition data for 2021, 2022 and 2023 is not available, however the NHSAC published this for 2024.
# Specifically, they reported 177,000 gross constructions and 155,000 net constructions.
# Therefore, we can calculate the ratio of demolitions to constructions as (177000 - 155000) / 177000
# We will assume the demolition ratio was similar in 2021-23 to 2024, and use it to calculate the net constructions.
# There is a slight conceptual difference between net to gross constructions ratio, and demolition ratio, but this
# is the best approximation using the data available and is unlikely to lead to a significant difference.
# Reference: https://nhsac.gov.au/sites/nhsac.gov.au/files/2025-05/ar-state-housing-system-2025.pdf (PDF page 13)
demolition_ratio =  (177000 - 155000) / 177000
# We need to know the fraction of homes built that are additional to existing stock, which is calculated by 1 minus the demolition ratio
net_construction_ratio = 1 - demolition_ratio

annual_net_construction_rates = {}
annual_net_construction_rates[2021] = sum(quarterly_gross_dwellings_completed_2021.values()) * net_construction_ratio
annual_net_construction_rates[2022] = sum(quarterly_gross_dwellings_completed_2022.values()) * net_construction_ratio
annual_net_construction_rates[2023] = sum(quarterly_gross_dwellings_completed_2023.values()) * net_construction_ratio

# Based on these rates, calculate the number of dwellings present in Australia at the end of each year
# The 0.4 in the below calculation was used because the 2021 census took place on August 10th, which is ~61% of the
# way through the year. So we need to add 39% of the years constructions after this to get the total at year end.
year_end_dwellings = {}
year_end_dwellings[2021] = census_housing_totals[2021] + annual_net_construction_rates[2021] * 0.39
year_end_dwellings[2022] = year_end_dwellings[2021] + annual_net_construction_rates[2022]
year_end_dwellings[2023] = year_end_dwellings[2022] + annual_net_construction_rates[2023]

# For 2024, the NHSAC published the net construction data for the year to December 2024, which was 155,000.
# We will use this to calculate the number of homes in Australia as of June 30 2024, which 50% of the way through the year.
# The reason this date was picked is because the age distribution (which will be used subsequently) is published for
# June 30 of each year.
# Reference: https://nhsac.gov.au/sites/nhsac.gov.au/files/2025-05/ar-state-housing-system-2025.pdf (PDF page 13)
# annual_net_construction_2024 = 155000
june_30_2024_dwellings = year_end_dwellings[2023] + 155000 * 0.5

# # Step 2: Calculate the number of homes required to adequately accommodate the population of Australia in 1996 and 2024

# This calculation uses the Propensity Method to calculate the number of households that our population would form if
# housing were affordable, in 1996 and 2024.
# The term "household" refers to a group of people living together, such as a family with two parents and children
# living together, a single parent with children, or a shared house. Each type of household contains a different
# number of people.
# As each household occupies one home, this will determine the number of homes required.
# The number of households is calculated based on the age structure of the population, and the propensity of each age
# group to live in each type of household.
# Overall method reference:
# https://www.abs.gov.au/methodologies/household-and-family-projections-australia-methodology/2021-2046

# To accomplish this, the calculation applies the 1996 living arrangement propensities, first to the 1996 population
# age distribution, then to the 2024 population age distribution.
# This approach has been reviewed as part of a larger calculation by Australian demographer Dr Tom Wilson, who stated:
# “My sense is that your approach provides a reasonable approximate estimate of the number of dwellings needed to
# adequately house the population - provided that the definition of ‘adequately house’ and the other assumptions in
# the calculations are made explicit.”
# To be clear, the above statement was made in reference to an extended version of the present calculation that
# accounted for rental vacancy requirements and other factors.
# However, as these all scale linearly with the number of households formed, they do not affect the calculation of the
# percentage change, which is the aim of the present code.

# Therefore, the first step is to define a variable, containing the age structure of the population.
# The below variable contains the number of people in Australia from ages 0 to 100+, in 1996 and 2024.
# Reference: https://www.abs.gov.au/statistics/people/population/national-state-and-territory-population/latest-release#data-downloads
# Specifically, the table named: Population - Australia: Population at 30 June, by sex and single year of age, Aust. from 1971 onwards
age_distributions = {}

age_distributions[1996] = [254191, 258399, 259111, 260095, 259706, 264238, 264453, 258503, 256814, 256455, 260227,
                           259657, 261092, 262527, 259118, 256579, 252536, 251947, 253262, 257368, 261886, 270960,
                           274857, 284656, 296397, 302101, 283544, 280644, 273593, 269900, 274433, 279228, 291571,
                           296338, 297198, 301949, 294968, 287648, 285818, 279806, 277876, 271859, 273076, 269354,
                           257521, 261802, 257756, 250297, 256217, 262712, 219096, 214834, 206230, 187201, 182591,
                           175625, 169600, 163415, 159655, 155042, 147787, 142003, 140614, 139001, 137591, 144957,
                           138880, 137283, 135695, 131972, 131011, 122081, 120946, 115278, 110845, 105789, 94773,
                           76330, 73872, 70550, 66242, 61426, 58138, 50724, 44542, 38438, 33582, 26293, 22233,
                           18308, 14901, 11703, 9310, 7135, 5393, 4289, 3229, 1868, 1478, 1224, 1521]

age_distributions[2024] = [290273, 294140, 314380, 306475, 304822, 312523, 315284, 322093, 331378, 329264, 332697, 335957,
                      335843, 333212, 336567, 333839, 334432, 331089, 326702, 335882, 340771, 339951, 348670, 373366,
                      385283, 386277, 393204, 399777, 404058, 410319, 407166, 406433, 404754, 409721, 409105, 402172,
                      397489, 395612, 396305, 392898, 388272, 385597, 372591, 361338, 343466, 334802, 324720, 321930,
                      322107, 324603, 329059, 336024, 347445, 350000, 326709, 321473, 308141, 301135, 299827, 302851,
                      310528, 313294, 309968, 306174, 294002, 287194, 279863, 271535, 264951, 255548, 246581, 242228,
                      233629, 229160, 222612, 213702, 211191, 212113, 173612, 161493, 148185, 129533, 122709, 109596,
                      101343, 91817, 81825, 72631, 62803, 53030, 44521, 38226, 31777, 27030, 21868, 16548,
                      12198, 8849, 6794, 4493, 6363]

# The next step is to define a variable containing the "living arrangement propensities".
# This variable contains the proportion of each age group residing in each type of household.
# This data is  collected at each census.
# Note that rows of zeroes in the below variable correspond to blank rows between categories.
# Also note that the "lone male" and "lone female" rows contain percentages of the total age bracket, not just of males or females
# Reference: https://www.abs.gov.au/AUSSTATS/subscriber.nsf/log?openagent&32360do005_20062031.xls&3236.0&Data%20Cubes&F8A889B31D7CA870CA25773B0017EC1D&0&2006%20to%202031&08.06.2010&Latest
# Specifically, Table 1.2 Living arrangement propensities, Australia, 1996 Census
living_propensities_1996 = [
    # Couple families with children
    # Husband, wife or partner
    [0.0, 0.0, 0.0, 0.7, 8.2, 28.5, 53.9, 66.2, 67.1, 59.7, 45.6, 30.8, 19.7, 12.1, 7.3, 4.5, 2.7, 1.4],
    # Child
    [85.3, 82.8, 80.7, 66.6, 33.4, 11.9, 4.1, 2.0, 1.1, 0.6, 0.3, 0.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
    # Other related individual (couple with children)
    [0.0, 0.0, 0.0, 0.8, 0.7, 0.5, 0.4, 0.2, 0.2, 0.2, 0.3, 0.6, 0.9, 1.3, 1.7, 2.2, 2.7, 2.9],
    # Blank row
    [0.0]*18,
    # Couple families without children
    # Husband, wife or partner
    [0.0, 0.0, 0.0, 1.6, 14.5, 25.8, 16.5, 9.5, 10.1, 18.4, 32.5, 46.3, 54.4, 56.7, 53.6, 45.1, 32.3, 15.5],
    # Other related individual (couple without children)
    [0.0, 0.0, 0.0, 0.5, 0.5, 0.3, 0.1, 0.1, 0.1, 0.1, 0.2, 0.2, 0.3, 0.3, 0.5, 0.9, 1.7, 3.3],
    # Blank row
    [0.0]*18,
    # One-parent families
    # Male parent
    [0.0, 0.0, 0.0, 0.1, 0.1, 0.3, 0.5, 0.9, 1.4, 1.6, 1.4, 1.1, 0.9, 0.8, 0.8, 0.8, 0.9, 1.0],
    # Female parent
    [0.0, 0.0, 0.0, 0.7, 3.1, 4.5, 5.6, 6.5, 6.7, 5.7, 4.4, 3.4, 3.1, 3.1, 3.3, 3.7, 4.2, 4.9],
    # Child (one-parent family)
    [14.6, 17.1, 18.5, 15.1, 7.6, 3.7, 2.1, 1.7, 1.5, 1.4, 1.2, 1.0, 0.7, 0.3, 0.1, 0.0, 0.0, 0.0],
    # Other related individual (one-parent family)
    [0.0, 0.0, 0.0, 0.5, 0.4, 0.3, 0.2, 0.2, 0.2, 0.2, 0.3, 0.4, 0.5, 0.5, 0.6, 0.7, 0.8, 0.9],
    # Blank row
    [0.0]*18,
    # Other families
    # Related individual
    [0.0, 0.0, 0.0, 2.1, 3.8, 2.2, 1.1, 0.7, 0.5, 0.5, 0.5, 0.7, 0.9, 1.2, 1.5, 1.7, 1.8, 1.6],
    # Blank row
    [0.0]*18,
    # Group households
    # Group household member
    [0.0, 0.0, 0.0, 4.5, 15.5, 10.4, 5.1, 2.9, 2.3, 2.1, 2.1, 2.0, 1.9, 1.8, 1.6, 1.5, 1.2, 0.9],
    # Blank row
    [0.0]*18,
    # Lone person households
    # Male lone person
    [0.0, 0.0, 0.0, 0.8, 3.4, 5.1, 5.3, 5.0, 4.8, 4.8, 5.1, 5.6, 6.2, 6.9, 7.2, 7.9, 8.4, 7.3],
    # Female lone person
    [0.0, 0.0, 0.0, 0.8, 2.9, 3.3, 2.9, 2.6, 2.8, 3.5, 4.8, 6.5, 9.2, 13.2, 18.8, 25.3, 29.9, 25.5],
    # Usual resident of a non-private dwelling
    [0.1, 0.1, 0.8, 3.3, 2.4, 1.3, 0.9, 0.8, 0.7, 0.7, 0.8, 0.9, 1.1, 1.5, 2.6, 5.6, 13.2, 34.6],
]

# We also need to know the average number of people per group household and per "other family" household.
# To calculate this, we take weighted means of the 1996 census Basic Community Profiles, which shows the number of
# group households and "other family" households with 1 to 6+ inhabitants, and total of each household type.
# The below are from Table 26 and assume an insignificant number of households with more than 6 inhabitants.
# https://ia801501.us.archive.org/30/items/1996-01-bcp-0-australia/1996_01_BCP_0_Australia.pdf
# These come out to 2.32 for "other family" and 2.33 for group households.
other_family_group_household_size = (62388 * 2 + 16270 *3 + 3524 * 4 + 731 * 5 + 241 * 6) / 83158
group_household_size = (200273*2 + 48455*3 + 13090*4 + 3026*5 + 1158*6) / 266002

# For each year, calculate the number of homes needed
households_formed_if_affordable = []
for age_distribution_year in [1996, 2024]:

    age_distribution = age_distributions[age_distribution_year]
    # The age structure table consists of the number of people of each age, from 0 to 100+.
    # However, the living propensities are grouped in 5 year age brackets, such as 0-4, up to 85+.
    # Therefore, we use the following code block to split the age structure table into these brackets
    population_by_bracket = {}
    for start in range(0, 85, 5):
        end = start + 4
        population_by_bracket[f"{start}-{end}"] = sum(age_distribution[start:end+1])
    population_by_bracket["85+"] = sum(age_distribution[85:])

    # Calculate the number of households that would be formed with 1996 propensities
    total_households = 0
    for i, bracket_population in enumerate(population_by_bracket.values()):
        # Number of partners living in family households with 2 partners. Divide by 2, because 2 partners.
        total_households = total_households + living_propensities_1996[0][i] / 100 * bracket_population / 2
        # Number of partners living in 2 partner households without children. Divide by 2, because 2 partners.
        total_households = total_households + living_propensities_1996[4][i] / 100 * bracket_population / 2
        # Number of male parents living in single parent households with children. Divide by 1, because 1 parent.
        total_households = total_households + living_propensities_1996[7][i] / 100 * bracket_population / 1
        # Number of female parents living in single parent households with children. Divide by 1, because 1 parent.
        total_households = total_households + living_propensities_1996[8][i] / 100 * bracket_population / 1
        # Number of related people living in an "other family" household. Divide by average other family group household size.
        total_households = total_households + living_propensities_1996[12][i] / 100 * bracket_population / other_family_group_household_size
        # Number of unrelated people living in an "other family" household. Divide by average group household size.
        total_households = total_households + living_propensities_1996[14][i] / 100 * bracket_population / group_household_size
        # Number of males living by themselves. Divide by 1, because 1 person per household.
        total_households = total_households + living_propensities_1996[16][i] / 100 * bracket_population / 1
        # Number of females living by themselves. Divide by 1, because 1 person per household.
        total_households = total_households + living_propensities_1996[17][i] / 100 * bracket_population / 1

    # Record the number of homes that would be formed
    households_formed_if_affordable.append(total_households)

# Step 3: Calculate the percentage increases in homes required and dwelling stock
homes_required_percentage_increase = ((households_formed_if_affordable[1] - households_formed_if_affordable[0]) /
                                      households_formed_if_affordable[0] * 100)
homes_percentage_increase = (june_30_2024_dwellings - census_housing_totals[1996]) / census_housing_totals[1996] * 100
percentage_point_gap = homes_required_percentage_increase - homes_percentage_increase

# Display the results
print(f'Percentage increase in dwelling stock between 1996 and 2024 = {homes_percentage_increase:.2f}%')
print(f'Percentage increase in homes required between 1996 and 2024 = {homes_required_percentage_increase:.2f}%')
print(f'So between 1996 and 2024, the percentage increase in homes required exceeded the percentage increase in dwelling stock by {percentage_point_gap:.2f} percentage points.')

# (quarterly_gross_dwellings_completed_2021["Dec-2021"] + quarterly_gross_dwellings_completed_2021["Sep-2021"] * .56) * net_construction_ratio
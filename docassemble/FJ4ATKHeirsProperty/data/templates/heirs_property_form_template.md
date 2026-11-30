% if referring_org == 'LASOCBA':
**LEGAL AID SOCIETY OF THE ORANGE COUNTY BAR ASSOCIATION (LASOCBA)**
% elif referring_org == 'CLS':
**COMMUNITY LEGAL SERVICES (CLS)**
% endif
**PROBATE QUESTIONNAIRE**

${'##'} About the People
1. Client Name: ${ client_name }
1. Client Address: ${ client_address_street }${ ", " + client_address_unit if client_address_unit else "" }, ${ client_address_city }, ${ client_address_state }, ${ client_address_zip }
1. Relation to Decedent: ${ relation_to_decedent }
1. Decedent Name: ${ decedent_name }
1. Decedent Date of Birth: ${ "Unknown" if decedent_date_of_birth_unknown else decedent_date_of_birth }
1. Decedent Social Security Number: ${ "Unknown" if decedent_social_security_number_unknown else decedent_social_security_number }
% if decedent_last_known_address_unknown:
1. Decedent Last Known Address: Unknown
% else:
1. Decedent Last Known Address: ${ decedent_last_known_address_street }${ ", " + decedent_last_known_address_unit if decedent_last_known_address_unit else "" }, ${ decedent_last_known_address_city }, ${ decedent_last_known_address_state }, ${ decedent_last_known_address_zip }
% endif
1. Decedent Date of Death: ${ "Unknown" if decedent_date_of_death_unknown else decedent_date_of_death }
1. Decedent State of Domicile: ${ "Unknown" if decedent_state_of_domicile_unknown else decedent_state_of_domicile }
1. Decedent County of Domicile: ${ "Unknown" if decedent_county_of_domicile_unknown else decedent_county_of_domicile }
1. Decedent State of Death: ${ "Unknown" if decedent_state_of_death_unknown else decedent_state_of_death }
1. Decedent County of Death: ${ "Unknown" if decedent_county_of_death_unknown else decedent_county_of_death }

${'##'} Family and Former Spouses
1. Married at death: ${ ynu(married_at_death) }
  % if married_at_death:
1. Date of marriage: ${ "Unknown" if date_of_marriage_unknown else date_of_marriage }
1. Surviving spouse: ${ ynu(client_is_surviving_spouse) }
  % if client_is_surviving_spouse:
1. Years married: ${ surviving_spouse_marriage_length }
1. Other states residence: ${ ynu(spouse_resided_other_states) }
% if other_state_list:
1. States of residence:
% for item in other_state_list:
    - State: ${ item.list_states_other_than_florida }
% endfor
% endif
  % endif
  % endif
1. Ever divorced: ${ ynu(decedent_divorced) }
% if former_spouse_list:
1. Former spouses:
% for item in former_spouse_list:
    - Name: ${ item.former_spouse_name }
    - Divorce date: ${ "Unknown" if item.former_spouse_divorce_date_unknown else item.former_spouse_divorce_date }
    - Deceased: ${ ynu(item.former_spouse_deceased) }
  % if item.former_spouse_deceased:
    - Date of death: ${ "Unknown" if item.former_spouse_date_of_death_unknown else item.former_spouse_date_of_death }
  % endif
% endfor
% endif
1. Property with deceased former spouse: ${ ynu(property_with_deceased_former_spouse) }
  % if property_with_deceased_former_spouse:
% if property_with_deceased_former_spouse_address_unknown:
1. Property address: Unknown
% else:
1. Property address: ${ property_with_deceased_former_spouse_address_street }${ ", " + property_with_deceased_former_spouse_address_unit if property_with_deceased_former_spouse_address_unit else "" }, ${ property_with_deceased_former_spouse_address_city }, ${ property_with_deceased_former_spouse_address_state }, ${ property_with_deceased_former_spouse_address_zip }
% endif
  % endif

${'##'} Heirs
% for group in [heir_children, heir_grandchildren, heir_siblings, heir_parents]:

${'###'} ${ group.title }
1. ${ group.gate_label }: ${ ynu(group.has_any) }
% for item in group:
1. Name: ${ item.heir_name }
    - Relationship: ${ item.heir_relationship or "Unknown" }
    - Living: ${ ynu(item.heir_living) }
  % if item.heir_living is False:
    - Date of death: ${ "Unknown" if item.heir_date_of_death_unknown else item.heir_date_of_death }
  % else:
    - Address: ${ heir_address(item) }
    - Date of birth: ${ "Unknown" if item.heir_date_of_birth_unknown else item.heir_date_of_birth }
  % endif
% endfor
% endfor

${'##'} Property
1. Real property owned: ${ ynu(real_property_exists) }
  % if real_property_exists:
% if real_property_address_unknown:
1. Real property address: Unknown
% else:
1. Real property address: ${ real_property_address_street }${ ", " + real_property_address_unit if real_property_address_unit else "" }, ${ real_property_address_city }, ${ real_property_address_state }, ${ real_property_address_zip }
% endif
1. Fair market value: ${ "Unknown" if real_property_fmv_unknown else currency(real_property_fmv) }
1. Real property ownership: ${ "Unknown" if real_property_ownership_unknown else real_property_ownership }
1. Mortgage balance: ${ "Unknown" if real_property_mortgage_balance_unknown else currency(real_property_mortgage_balance) }
1. Homestead: ${ ynu(real_property_homestead) }
  % endif
1. Personal property owned: ${ ynu(personal_property_exists) }
% if personal_property_list:
1. Personal property items:
% for item in personal_property_list:
    - Property type: ${ ", ".join(item.personal_property_type.true_values()) }
    - Current location: ${ "Unknown" if item.personal_property_current_location_unknown else item.personal_property_current_location }
    - Fair market value: ${ "Unknown" if item.personal_property_fmv_unknown else currency(item.personal_property_fmv) }
    - Ownership: ${ "Unknown" if item.personal_property_ownership_unknown else item.personal_property_ownership }
    - Loan balance: ${ "Unknown" if item.personal_property_loan_balance_unknown else currency(item.personal_property_loan_balance) }
% endfor
% endif

${'##'} Cash and Insurance
1. Had cash: ${ ynu(has_cash) }
  % if has_cash:
1. Cash amount: ${ "Unknown" if cash_unknown else currency(cash) }
  % endif
1. Bank account: ${ ynu(bank_account_exists) }
  % if bank_account_exists:
1. Joint account: ${ ynu(bank_account_joint) }
1. Bank account beneficiary: ${ "Unknown" if bank_account_beneficiary_unknown else bank_account_beneficiary }
  % endif
1. Had life insurance: ${ ynu(has_life_insurance) }
  % if has_life_insurance:
1. Life insurance value: ${ "Unknown" if life_insurance_fmv_unknown else currency(life_insurance_fmv) }
1. Life insurance beneficiary: ${ "Unknown" if life_insurance_beneficiary_unknown else life_insurance_beneficiary }
  % endif
1. Had annuity: ${ ynu(has_annuity) }
  % if has_annuity:
1. Annuity value: ${ "Unknown" if annuity_fmv_unknown else currency(annuity_fmv) }
1. Annuity employer: ${ "Unknown" if annuity_employer_unknown else annuity_employer }
1. Annuity beneficiary: ${ "Unknown" if annuity_beneficiary_unknown else annuity_beneficiary }
  % endif

${'##'} Other Assets
1. Has IRA: ${ ynu(has_ira) }
  % if has_ira:
1. IRA fair market value: ${ "Unknown" if ira_fmv_unknown else currency(ira_fmv) }
1. IRA employer name: ${ "Unknown" if ira_employer_unknown else ira_employer }
1. IRA beneficiary: ${ "Unknown" if ira_beneficiary_unknown else ira_beneficiary }
  % endif
1. Has stocks or bonds: ${ ynu(has_stocks_bonds) }
  % if has_stocks_bonds:
1. Stocks or bonds fair market value: ${ "Unknown" if stocks_bonds_fmv_unknown else currency(stocks_bonds_fmv) }
1. Stocks or bonds employer name: ${ "Unknown" if stocks_bonds_employer_unknown else stocks_bonds_employer }
1. Stocks or bonds beneficiary: ${ "Unknown" if stocks_bonds_beneficiary_unknown else stocks_bonds_beneficiary }
  % endif
1. Has retirement account: ${ ynu(has_retirement) }
  % if has_retirement:
1. Retirement account fair market value: ${ "Unknown" if retirement_fmv_unknown else currency(retirement_fmv) }
1. Retirement account employer name: ${ "Unknown" if retirement_employer_unknown else retirement_employer }
1. Retirement account beneficiary: ${ "Unknown" if retirement_beneficiary_unknown else retirement_beneficiary }
  % endif
1. Has U.S. savings bonds: ${ ynu(has_us_savings_bonds) }
  % if has_us_savings_bonds:
1. U.S. savings bonds: ${ "Unknown" if us_savings_bonds_unknown else us_savings_bonds }
  % endif
1. Owned a business: ${ ynu(owned_business) }
1. Has other assets: ${ ynu(has_other_assets) }
  % if has_other_assets:
1. Other assets: ${ "Unknown" if other_assets_unknown else other_assets }
  % endif
1. Safe deposit box: ${ ynu(safe_deposit_box) }

${'##'} Will and Probate
1. Has a Will: ${ ynu(has_will) }
  % if has_will:
1. Will date: ${ "Unknown" if will_date_unknown else will_date }
1. Codicil exists: ${ ynu(codicil_exists) }
  % if codicil_exists:
1. Codicil date: ${ "Unknown" if codicil_date_unknown else codicil_date }
  % endif
1. Original or copy: ${ "Unknown" if will_original_or_copy_unknown else will_original_or_copy }
1. Current Will location: ${ "Unknown" if will_current_location_unknown else will_current_location }
1. Will contest: ${ ynu(will_contest) }
  % if will_contest:
1. Will contest reason: ${ "Unknown" if will_contest_reason_unknown else will_contest_reason }
  % endif
1. Will names beneficiaries: ${ ynu(has_will_beneficiaries) }
% if will_beneficiary_list:
1. Will beneficiaries:
% for item in will_beneficiary_list:
    - Name: ${ item.will_beneficiary_name }
    - Relationship: ${ "Unknown" if item.will_beneficiary_relationship_unknown else item.will_beneficiary_relationship }
% endfor
% endif
1. Personal Representative: ${ "Unknown" if personal_representative_unknown else personal_representative }
1. Alternate Personal Representative: ${ "Unknown" if alternate_personal_representative_unknown else alternate_personal_representative }
  % endif
1. Probate contest person: ${ ynu(has_probate_contest_person) }
  % if has_probate_contest_person:
1. Probate contest person name: ${ "Unknown" if probate_contest_person_unknown else probate_contest_person }
  % endif
1. Has a trust: ${ ynu(has_trust) }

${'##'} Death and Documents
1. Access to original death certificate: ${ ynu(access_original_death_certificate) }
  % if not access_original_death_certificate:
1. Reason no original death certificate: ${ access_original_death_certificate_reason }
  % endif
1. Fee waiver application: ${ ynu(has_fee_waiver_application) }
1. Proof of paid funeral bill: ${ ynu(proof_funeral_bill_paid) }
1. Death in facility: ${ ynu(death_in_facility) }
  % if death_in_facility:
1. Facility bill paid: ${ ynu(facility_bill_paid) }
  % endif
1. Decedent had creditors: ${ ynu(creditors_exists) }
% if creditor_list:
1. Creditors:
% for item in creditor_list:
    - Creditor details: ${ item.creditors_details }
% endfor
% endif

${'##'} Sign Here
1. Client signature: ${ client_signature }
1. Date: ${ client_signature_date }
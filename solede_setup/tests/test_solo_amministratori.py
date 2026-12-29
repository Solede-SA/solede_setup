"""Le funzioni che cancellano e ricreano dati (pulizie e importazioni) rispondono solo a «System Manager».

La prova legge il codice e non le chiama: senza il controllo cancellerebbero davvero i dati del sito di prova."""

import ast
import inspect
from importlib import import_module
from textwrap import dedent

from frappe.tests import UnitTestCase

DOCTYPE = "solede_setup.solede_setup.doctype"
CANCELLANO = (
	"setup_profile.setup_profile.cleanup_all_data",
	"setup_profile.setup_profile.cleanup_global_data",
	"cost_center_importer.cost_center_importer.import_cost_centers",
	"country_importer.country_importer.import_countries",
	"country_renamer.country_renamer.rename_countries",
	"customer_group_importer.customer_group_importer.import_customer_groups",
	"item_group_importer.item_group_importer.import_item_groups",
	"mode_of_payment_importer.mode_of_payment_importer.import_modes_of_payment",
	"payment_terms_importer.payment_terms_importer.import_payment_terms",
	"payment_terms_importer.payment_terms_importer.create_templates_from_terms",
	"supplier_group_importer.supplier_group_importer.import_supplier_groups",
	"tax_template_importer.tax_template_importer.import_tax_templates",
	"territory_importer.territory_importer.import_territories",
	"warehouse_importer.warehouse_importer.import_warehouses",
)


class TestSoloAmministratori(UnitTestCase):
	def test_il_controllo_del_ruolo_e_la_prima_istruzione(self):
		for percorso in CANCELLANO:
			modulo, nome = f"{DOCTYPE}.{percorso}".rsplit(".", 1)
			funzione = ast.parse(dedent(inspect.getsource(getattr(import_module(modulo), nome)))).body[0]
			prima = funzione.body[1 if ast.get_docstring(funzione) else 0]
			with self.subTest(percorso):
				self.assertEqual(ast.unparse(prima), "frappe.only_for('System Manager')")

"""مولّد تلقائياً — مكتبة qiskit_mitigation لـ APL.

مكتبة qiskit_mitigation للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qiskit_mitigation، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QISKIT_MITIGATION_FUNCS = {
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_بر_سيركويت_تشيكس_أضف_بر_سيركويت_نون_ماركوفيان_خطأ_تشيكس": "qiskit_mitigation.postselection.passes.add_pre_circuit_checks.AddPreCircuitNonMarkovianErrorChecks",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_بر_سيركويت_تشيكس_أضف_بر_سيركويت_نون_ماركوفيان_خطأ_تشيكس_شغّل": "qiskit_mitigation.postselection.passes.add_pre_circuit_checks.AddPreCircuitNonMarkovianErrorChecks.run",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_بوست_سيركويت_تشيكس_أضف_بوست_سيركويت_نون_ماركوفيان_خطأ_تشيكس": "qiskit_mitigation.postselection.passes.add_post_circuit_checks.AddPostCircuitNonMarkovianErrorChecks",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_بوست_سيركويت_تشيكس_أضف_بوست_سيركويت_نون_ماركوفيان_خطأ_تشيكس_شغّل": "qiskit_mitigation.postselection.passes.add_post_circuit_checks.AddPostCircuitNonMarkovianErrorChecks.run",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بر_سيركويت_تشيكس_أضف_سبيكتاتور_بر_سيركويت_نون_ماركوفيان_خطأ_تشيكس": "qiskit_mitigation.postselection.passes.add_spectator_pre_circuit_checks.AddSpectatorPreCircuitNonMarkovianErrorChecks",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بر_سيركويت_تشيكس_أضف_سبيكتاتور_بر_سيركويت_نون_ماركوفيان_خطأ_تشيكس_شغّل": "qiskit_mitigation.postselection.passes.add_spectator_pre_circuit_checks.AddSpectatorPreCircuitNonMarkovianErrorChecks.run",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بوست_سيركويت_تشيكس_أضف_سبيكتاتور_بوست_سيركويت_نون_ماركوفيان_خطأ_تشيكس": "qiskit_mitigation.postselection.passes.add_spectator_post_circuit_checks.AddSpectatorPostCircuitNonMarkovianErrorChecks",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بوست_سيركويت_تشيكس_أضف_سبيكتاتور_بوست_سيركويت_نون_ماركوفيان_خطأ_تشيكس_شغّل": "qiskit_mitigation.postselection.passes.add_spectator_post_circuit_checks.AddSpectatorPostCircuitNonMarkovianErrorChecks.run",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_كس_بولس_نوع_X_بولس_نوع": "qiskit_mitigation.postselection.passes.x_pulse_type.XPulseType",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتور_بوست_سيليكتور": "qiskit_mitigation.postselection.post_selector.PostSelector",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتور_بوست_سيليكتور_فروم_سيركويت": "qiskit_mitigation.postselection.post_selector.PostSelector.from_circuit",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتور_بوست_سيليكتور_كومبوت_ماسك": "qiskit_mitigation.postselection.post_selector.PostSelector.compute_mask",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتور_بوست_سيليكتيون_ستراتيجي": "qiskit_mitigation.postselection.post_selector.PostSelectionStrategy",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتيون_سوماري_بوست_سيليكتيون_سوماري": "qiskit_mitigation.postselection.post_selection_summary.PostSelectionSummary",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتيون_سوماري_بوست_سيليكتيون_سوماري_فروم_سيركويت": "qiskit_mitigation.postselection.post_selection_summary.PostSelectionSummary.from_circuit",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_كسلو_جات_X_سلو_جات": "qiskit_mitigation.postselection.xslow_gate.XSlowGate",
    "قيسكيت_ميتيجاتيون_بيك_PEC": "qiskit_mitigation.pec.PEC",
    "قيسكيت_ميتيجاتيون_بيك_PEC_إنشاء_ينستانك_فروم_باسثراوغ_بيانات": "qiskit_mitigation.pec.PEC.create_instance_from_passthrough_data",
    "قيسكيت_ميتيجاتيون_بيك_PEC_بريبار": "qiskit_mitigation.pec.PEC.prepare",
    "قيسكيت_ميتيجاتيون_بيك_PEC_بوستبروسيس": "qiskit_mitigation.pec.PEC.postprocess",
    "قيسكيت_ميتيجاتيون_بيك_PEC_كالكولات_جاما": "qiskit_mitigation.pec.PEC.calculate_gamma",
    "قيسكيت_ميتيجاتيون_بيك_PEC_كومبوت_يكسبيكتاتيون_قيمة_بيك": "qiskit_mitigation.pec.PEC.compute_expectation_value_pec",
    "قيسكيت_ميتيجاتيون_تريكس_TREX": "qiskit_mitigation.trex.TREX",
    "قيسكيت_ميتيجاتيون_تريكس_TREX_إنشاء_ينستانك_فروم_باسثراوغ_بيانات": "qiskit_mitigation.trex.TREX.create_instance_from_passthrough_data",
    "قيسكيت_ميتيجاتيون_تريكس_TREX_بريبار": "qiskit_mitigation.trex.TREX.prepare",
    "قيسكيت_ميتيجاتيون_تريكس_TREX_تريكس_فاكتورس_يتش_تيرم": "qiskit_mitigation.trex.TREX.trex_factors_each_term",
    "قيسكيت_ميتيجاتيون_تريكس_TREX_كالكولات_تريكس_عامل": "qiskit_mitigation.trex.TREX.calculate_trex_factor",
    "قيسكيت_ميتيجاتيون_تريكس_TREX_كومبوت_نويس_موديل": "qiskit_mitigation.trex.TREX.compute_noise_model",
    "قيسكيت_ميتيجاتيون_تريكس_TREX_يملك_كاليبراتيون_نتيجة": "qiskit_mitigation.trex.TREX.has_calibration_result",
    "قيسكيت_ميتيجاتيون_زن_بي_PEA": "qiskit_mitigation.zne.pea.PEA",
    "قيسكيت_ميتيجاتيون_زن_بي_PEA_إنشاء_ينستانك_فروم_باسثراوغ_بيانات": "qiskit_mitigation.zne.pea.PEA.create_instance_from_passthrough_data",
    "قيسكيت_ميتيجاتيون_زن_بي_PEA_بريبار": "qiskit_mitigation.zne.pea.PEA.prepare",
    "قيسكيت_ميتيجاتيون_زن_بي_PEA_بوستبروسيس": "qiskit_mitigation.zne.pea.PEA.postprocess",
    "قيسكيت_ميتيجاتيون_زن_بي_PEA_كومبوت_يكسبيكتاتيون_قيمة_بي": "qiskit_mitigation.zne.pea.PEA.compute_expectation_value_pea",
    "قيسكيت_ميتيجاتيون_زن_جات_فولدينج_جات_فولدينج": "qiskit_mitigation.zne.gate_folding.GateFolding",
    "قيسكيت_ميتيجاتيون_زن_جات_فولدينج_جات_فولدينج_إنشاء_ينستانك_فروم_باسثراوغ_بيانات": "qiskit_mitigation.zne.gate_folding.GateFolding.create_instance_from_passthrough_data",
    "قيسكيت_ميتيجاتيون_زن_جات_فولدينج_جات_فولدينج_باس": "qiskit_mitigation.zne.gate_folding.GateFoldingPass",
    "قيسكيت_ميتيجاتيون_زن_جات_فولدينج_جات_فولدينج_باس_شغّل": "qiskit_mitigation.zne.gate_folding.GateFoldingPass.run",
    "قيسكيت_ميتيجاتيون_زن_جات_فولدينج_جات_فولدينج_بريبار": "qiskit_mitigation.zne.gate_folding.GateFolding.prepare",
    "قيسكيت_ميتيجاتيون_زن_جات_فولدينج_جات_فولدينج_بوستبروسيس": "qiskit_mitigation.zne.gate_folding.GateFolding.postprocess",
    "قيسكيت_ميتيجاتيون_زن_جات_فولدينج_جات_فولدينج_كومبوت_يكسبيكتاتيون_قيمة_جات_فولدينج": "qiskit_mitigation.zne.gate_folding.GateFolding.compute_expectation_value_gate_folding",
    "قيسكيت_ميتيجاتيون_ميتيجاتيون_تاسك_ميتيجاتيون_تاسك": "qiskit_mitigation.mitigation_task.MitigationTask",
    "قيسكيت_ميتيجاتيون_ميتيجاتيون_تاسك_ميتيجاتيون_تاسك_إنشاء_ينستانك_فروم_باسثراوغ_بيانات": "qiskit_mitigation.mitigation_task.MitigationTask.create_instance_from_passthrough_data",
    "قيسكيت_ميتيجاتيون_ميتيجاتيون_تاسك_ميتيجاتيون_تاسك_بريبار": "qiskit_mitigation.mitigation_task.MitigationTask.prepare",
    "قيسكيت_ميتيجاتيون_ميتيجاتيون_تاسك_ميتيجاتيون_تاسك_بوستبروسيس": "qiskit_mitigation.mitigation_task.MitigationTask.postprocess",
    "قيسكيت_ميتيجاتيون_ميتيجاتيون_تاسك_ميتيجاتيون_تاسك_جد_فريد_ليرس": "qiskit_mitigation.mitigation_task.MitigationTask.find_unique_layers",
    "قيسكيت_ميتيجاتيون_ميتيجاتيون_تاسك_ميتيجاتيون_تاسك_كومبوت_يكسبيكتاتيون_قيمة": "qiskit_mitigation.mitigation_task.MitigationTask.compute_expectation_value",
    "قيسكيت_ميتيجاتيون_نويس_إنشاء_بوستسيليكتيد_نويس_ماسك": "qiskit_mitigation.noise.create_postselected_noise_mask",
    "قيسكيت_ميتيجاتيون_وتيلس_ميسوريمينت_باسيس_جلب_ميسوريمينت_باسيس": "qiskit_mitigation.utils.measurement_bases.get_measurement_bases",
    "قيسكيت_ميتيجاتيون_وتيلس_وبسيرفابل_مابينجس_طبّق_وبسيرفابل_فيرتوال_إلى_كانونيكال": "qiskit_mitigation.utils.observable_mappings.map_observable_virtual_to_canonical",
    "قيسكيت_ميتيجاتيون_وتيلس_وبسيرفابل_مابينجس_طبّق_وبسيرفابل_يسا_إلى_فيرتوال": "qiskit_mitigation.utils.observable_mappings.map_observable_isa_to_virtual",
    "قيسكيت_ميتيجاتيون_وتيلس_وبسيرفابل_مابينجس_طبّق_وبسيرفابل_يسا_إلى_كانونيكال": "qiskit_mitigation.utils.observable_mappings.map_observable_isa_to_canonical",
    "قيسكيت_ميتيجاتيون_وتيلس_وتيلس_جد_كومبينيد_فريد_ليرس": "qiskit_mitigation.utils.utils.find_combined_unique_layers",
    "قيسكيت_ميتيجاتيون_وتيلس_وتيلس_حمّل_تاسكس_فروم_نتيجة": "qiskit_mitigation.utils.utils.load_tasks_from_result",
    "قيسكيت_ميتيجاتيون_وتيلس_يكسبيكتاتيون_قيم_يكسيكوتور_يكسبيكتاتيون_قيم": "qiskit_mitigation.utils.expectation_values.executor_expectation_values",
}

QISKIT_MITIGATION_CONSTS = {
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_بر_سيركويت_تشيكس_RX_PULSE_COUNT": "qiskit_mitigation.postselection.passes.add_pre_circuit_checks.RX_PULSE_COUNT",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_بر_سيركويت_تشيكس_افتراضي_PRE_CHECK_سوفيكس": "qiskit_mitigation.postselection.passes.add_pre_circuit_checks.DEFAULT_PRE_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_بوست_سيركويت_تشيكس_RX_PULSE_COUNT": "qiskit_mitigation.postselection.passes.add_post_circuit_checks.RX_PULSE_COUNT",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_بوست_سيركويت_تشيكس_افتراضي_POST_CHECK_سوفيكس": "qiskit_mitigation.postselection.passes.add_post_circuit_checks.DEFAULT_POST_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بر_سيركويت_تشيكس_RX_PULSE_COUNT": "qiskit_mitigation.postselection.passes.add_spectator_pre_circuit_checks.RX_PULSE_COUNT",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بر_سيركويت_تشيكس_افتراضي_سبيكتاتور_PRE_CREG_NAME": "qiskit_mitigation.postselection.passes.add_spectator_pre_circuit_checks.DEFAULT_SPECTATOR_PRE_CREG_NAME",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بوست_سيركويت_تشيكس_RX_PULSE_COUNT": "qiskit_mitigation.postselection.passes.add_spectator_post_circuit_checks.RX_PULSE_COUNT",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بوست_سيركويت_تشيكس_افتراضي_POST_CHECK_سوفيكس": "qiskit_mitigation.postselection.passes.add_spectator_post_circuit_checks.DEFAULT_POST_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_أضف_سبيكتاتور_بوست_سيركويت_تشيكس_افتراضي_سبيكتاتور_CREG_NAME": "qiskit_mitigation.postselection.passes.add_spectator_post_circuit_checks.DEFAULT_SPECTATOR_CREG_NAME",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_كس_بولس_نوع_X_بولس_نوع_RX": "qiskit_mitigation.postselection.passes.x_pulse_type.XPulseType.RX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_باسيس_كس_بولس_نوع_X_بولس_نوع_XSLOW": "qiskit_mitigation.postselection.passes.x_pulse_type.XPulseType.XSLOW",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتور_افتراضي_POST_CHECK_سوفيكس": "qiskit_mitigation.postselection.post_selector.DEFAULT_POST_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتور_افتراضي_PRE_CHECK_سوفيكس": "qiskit_mitigation.postselection.post_selector.DEFAULT_PRE_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتور_بوست_سيليكتيون_ستراتيجي_EDGE": "qiskit_mitigation.postselection.post_selector.PostSelectionStrategy.EDGE",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتور_بوست_سيليكتيون_ستراتيجي_NODE": "qiskit_mitigation.postselection.post_selector.PostSelectionStrategy.NODE",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتيون_سوماري_افتراضي_POST_CHECK_سوفيكس": "qiskit_mitigation.postselection.post_selection_summary.DEFAULT_POST_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتيون_سوماري_افتراضي_PRE_CHECK_سوفيكس": "qiskit_mitigation.postselection.post_selection_summary.DEFAULT_PRE_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_بوست_سيليكتيون_سوماري_افتراضي_سبيكتاتور_CREG_NAME": "qiskit_mitigation.postselection.post_selection_summary.DEFAULT_SPECTATOR_CREG_NAME",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_كونستانتس_RX_PULSE_COUNT": "qiskit_mitigation.postselection.constants.RX_PULSE_COUNT",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_كونستانتس_افتراضي_POST_CHECK_سوفيكس": "qiskit_mitigation.postselection.constants.DEFAULT_POST_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_كونستانتس_افتراضي_POST_سيليكتيون_سوفيكس": "qiskit_mitigation.postselection.constants.DEFAULT_POST_SELECTION_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_كونستانتس_افتراضي_PRE_CHECK_سوفيكس": "qiskit_mitigation.postselection.constants.DEFAULT_PRE_CHECK_SUFFIX",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_كونستانتس_افتراضي_سبيكتاتور_CREG_NAME": "qiskit_mitigation.postselection.constants.DEFAULT_SPECTATOR_CREG_NAME",
    "قيسكيت_ميتيجاتيون_بوستسيليكتيون_كونستانتس_افتراضي_سبيكتاتور_PRE_CREG_NAME": "qiskit_mitigation.postselection.constants.DEFAULT_SPECTATOR_PRE_CREG_NAME",
    "قيسكيت_ميتيجاتيون_تريكس_TREX_فيرسيون": "qiskit_mitigation.trex.TREX.VERSION",
    "قيسكيت_ميتيجاتيون_تريكس_TYPE_تشيكينج": "qiskit_mitigation.trex.TYPE_CHECKING",
    "قيسكيت_ميتيجاتيون_ميتيجاتيون_تاسك_ميتيجاتيون_تاسك_فيرسيون": "qiskit_mitigation.mitigation_task.MitigationTask.VERSION",
    "قيسكيت_ميتيجاتيون_وتيلس_وتيلس_TYPE_تشيكينج": "qiskit_mitigation.utils.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['qiskit_mitigation', 'qiskit_mitigation.mitigation_task', 'qiskit_mitigation.noise', 'qiskit_mitigation.pec', 'qiskit_mitigation.postselection.constants', 'qiskit_mitigation.postselection.passes.add_post_circuit_checks', 'qiskit_mitigation.postselection.passes.add_pre_circuit_checks', 'qiskit_mitigation.postselection.passes.add_spectator_post_circuit_checks', 'qiskit_mitigation.postselection.passes.add_spectator_pre_circuit_checks', 'qiskit_mitigation.postselection.passes.x_pulse_type', 'qiskit_mitigation.postselection.post_selection_summary', 'qiskit_mitigation.postselection.post_selector', 'qiskit_mitigation.postselection.xslow_gate', 'qiskit_mitigation.trex', 'qiskit_mitigation.utils.expectation_values', 'qiskit_mitigation.utils.measurement_bases', 'qiskit_mitigation.utils.observable_mappings', 'qiskit_mitigation.utils.utils', 'qiskit_mitigation.zne.gate_folding', 'qiskit_mitigation.zne.pea']
IMPORT_CHECK = r"(?<![\w.])(?:qiskit_mitigation)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QISKIT_MITIGATION_HELP = [
    "# qiskit_mitigation - مكتبة qiskit_mitigation للغة APL",
]

_QISKIT_MITIGATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qiskit_mitigation_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QISKIT_MITIGATION_CONSTS:
        return QISKIT_MITIGATION_CONSTS[word]
    if word in QISKIT_MITIGATION_FUNCS:
        return QISKIT_MITIGATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QISKIT_MITIGATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QISKIT_MITIGATION_TOKEN.sub(_qiskit_mitigation_replace, text)

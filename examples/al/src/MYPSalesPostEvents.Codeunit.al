// Status: Belum dikompilasi — sesuaikan signature event dengan symbols BC 29.x
codeunit 50102 "MYP Sales Post Events"
{
    [EventSubscriber(ObjectType::Codeunit, Codeunit::"Sales-Post", 'OnBeforePostSalesDoc', '', false, false)]
    local procedure CheckCustomerNoteBeforePost(var SalesHeader: Record "Sales Header"; var IsHandled: Boolean)
    var
        Customer: Record Customer;
        NoteErrInfo: ErrorInfo;
    begin
        if IsHandled then
            exit;

        if SalesHeader."Sell-to Customer No." = '' then
            exit;

        if not Customer.Get(SalesHeader."Sell-to Customer No.") then
            exit;

        if Customer."MYP Internal Note" = '' then begin
            NoteErrInfo.DataClassification(DataClassification::SystemMetadata);
            NoteErrInfo.Title('Validasi Demo MYP');
            NoteErrInfo.Message(StrSubstNo('MYP Internal Note pada Customer %1 masih kosong.', Customer."No."));
            NoteErrInfo.DetailedMessage('Buka Customer Card di CRONUS sandbox lalu isi field MYP Internal Note sebelum posting.');
            NoteErrInfo.AddNavigationAction('Buka Customer Card');
            Error(NoteErrInfo);
        end;
    end;
}

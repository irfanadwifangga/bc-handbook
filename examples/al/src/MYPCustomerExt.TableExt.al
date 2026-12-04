// Status: Belum dikompilasi — sesuaikan signature event dengan symbols BC 29.x
tableextension 50100 "MYP Customer Ext" extends Customer
{
    fields
    {
        field(50100; "MYP Internal Note"; Text[100])
        {
            Caption = 'MYP Internal Note';
            DataClassification = CustomerContent;
        }
    }
}

// Status: Belum dikompilasi — sesuaikan signature event dengan symbols BC 29.x
pageextension 50101 "MYP Customer Card Ext" extends "Customer Card"
{
    layout
    {
        addlast(General)
        {
            field("MYP Internal Note"; Rec."MYP Internal Note")
            {
                ApplicationArea = All;
                ToolTip = 'Catatan internal demo (prefix MYP) untuk latihan CRONUS sandbox.';
            }
        }
    }
}
